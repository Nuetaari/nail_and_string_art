import argparse
import json
import struct
import time
import zlib
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
from skimage.draw import line
from skimage.metrics import structural_similarity
from tqdm import tqdm


# NS v1: little-endian, 28-byte header, followed by a raw or zlib-wrapped
# DEFLATE payload. Each payload record is ULEB128(delta edge ID),
# ULEB128(multiplicity). CRC32 covers the stored payload bytes.
NS_MAGIC = b"NSIF"
NS_VERSION = 1
NS_DEFLATE = 1
NS_HEADER = struct.Struct("<4sBBHHHIIII")
UINT32_MAX = (1 << 32) - 1
MAX_IMAGE_SIZE = 4096  # Practical decoder memory limit.
MAX_RAW_PAYLOAD = 64 * 1024 * 1024


def quantize_opacity(opacity):
    if not 0 < opacity <= 1:
        raise ValueError("Opacity must be between 0 and 1")
    return max(1, round(opacity * 65535))


def edge_id(i, j, count):
    """Map an unordered nail pair to its triangular-matrix index."""
    i, j = sorted((i, j))
    if not 0 <= i < j < count:
        raise ValueError("Invalid nail pair")
    return i * (2 * count - i - 1) // 2 + j - i - 1


def edge_pair(identifier, count):
    """Invert edge_id using binary search over row starts."""
    if not 0 <= identifier < count * (count - 1) // 2:
        raise ValueError("Invalid edge ID")
    lo, hi = 0, count - 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        start = mid * (2 * count - mid - 1) // 2
        if start <= identifier:
            lo = mid
        else:
            hi = mid
    start = lo * (2 * count - lo - 1) // 2
    return lo, lo + 1 + identifier - start


def write_varint(value):
    """Unsigned LEB128, restricted to uint32."""
    if not 0 <= value <= UINT32_MAX:
        raise ValueError("Varint outside uint32 range")
    out = bytearray()
    while value >= 128:
        out.append((value & 127) | 128)
        value >>= 7
    out.append(value)
    return bytes(out)


def read_varint(data, offset):
    value = 0
    for shift in range(0, 35, 7):
        if offset >= len(data):
            raise ValueError("Truncated varint")
        byte = data[offset]
        offset += 1
        value |= (byte & 127) << shift
        if not byte & 128:
            if value > UINT32_MAX or (shift and byte == 0):
                raise ValueError("Invalid or noncanonical varint")
            return value, offset
    raise ValueError("Varint too long")


def validate_geometry(size, requested_nails, opacity_q):
    if not 16 <= size <= MAX_IMAGE_SIZE:
        raise ValueError(f"Image size must be 16..{MAX_IMAGE_SIZE}")
    if not 3 <= requested_nails <= 65535:
        raise ValueError("Requested nails must be 3..65535")
    if not 1 <= opacity_q <= 65535:
        raise ValueError("Invalid opacity field")
    nails = generate_nails(size, requested_nails)
    if len(nails) < 3:
        raise ValueError("Too few distinct nails")
    return nails


def encode_ns(path, size, requested_nails, opacity, strings):
    """Write an NS image from the optimizer's ordered list of nail pairs.

    The nail count in the header is the requested count BEFORE deduplication.
    Edge IDs use the effective count AFTER deduplication.
    """
    opacity_q = quantize_opacity(opacity)
    nails = validate_geometry(size, requested_nails, opacity_q)
    counts = Counter(edge_id(i, j, len(nails)) for i, j in strings)
    total = sum(counts.values())
    if total > UINT32_MAX:
        raise ValueError("Too many strings for NS v1")

    raw = bytearray()
    previous = 0
    for identifier, multiplicity in sorted(counts.items()):
        raw.extend(write_varint(identifier - previous))
        raw.extend(write_varint(multiplicity))
        previous = identifier
    if len(raw) > MAX_RAW_PAYLOAD:
        raise ValueError("NS payload exceeds implementation limit")

    raw = bytes(raw)
    compressed = zlib.compress(raw, level=9)
    flags, payload = (NS_DEFLATE, compressed) if len(compressed) < len(raw) else (0, raw)
    header = NS_HEADER.pack(
        NS_MAGIC, NS_VERSION, flags, size, requested_nails, opacity_q,
        total, len(counts), len(payload), zlib.crc32(payload),
    )
    path = Path(path)
    path.write_bytes(header + payload)
    return {
        "ns_file_bytes": len(header) + len(payload),
        "ns_header_bytes": len(header),
        "ns_payload_bytes": len(payload),
        "varint_payload_bytes": len(raw),
        "unique_connections": len(counts),
        "ns_deflate": bool(flags & NS_DEFLATE),
        "raw_uint16_pair_bytes": 4 * total,
    }


def raster_indices(nails, i, j, size, flat_mask):
    """Apply the same line rasterization and circular mask as the optimizer."""
    x1, y1 = nails[i]
    x2, y2 = nails[j]
    rows, cols = line(y1, x1, y2, x2)
    indices = (rows * size + cols).astype(np.int32)
    return indices[flat_mask[indices]]


def render_counts(counts, opacity):
    """Order-independent intensity reconstruction: I = 255*(1-alpha)^k."""
    return np.rint(255.0 * np.power(1.0 - opacity, counts)).astype(np.uint8)


def decode_ns(path):
    """Decode without any access to the original image or optimizer."""
    with Path(path).open("rb") as f:
        header = f.read(NS_HEADER.size)
        if len(header) != NS_HEADER.size:
            raise ValueError("Truncated NS header")
        magic, version, flags, size, requested, q, total, unique, payload_size, crc = NS_HEADER.unpack(header)
        if magic != NS_MAGIC or version != NS_VERSION:
            raise ValueError("Unsupported NS magic or version")
        if flags & ~NS_DEFLATE:
            raise ValueError("Unknown NS flags")
        nails = validate_geometry(size, requested, q)
        possible = len(nails) * (len(nails) - 1) // 2
        if unique > min(total, possible) or (total == 0) != (unique == 0):
            raise ValueError("Inconsistent string counts")

        # Each record contains two varints, at most 5 bytes each.
        limit = min(10 * unique, MAX_RAW_PAYLOAD)
        if payload_size > limit:
            raise ValueError("Invalid or oversized NS payload")
        payload = f.read(payload_size)
        if len(payload) != payload_size or f.read(1):
            raise ValueError("NS payload length mismatch")
    if zlib.crc32(payload) != crc:
        raise ValueError("NS payload CRC32 mismatch")

    if flags & NS_DEFLATE:
        decoder = zlib.decompressobj()
        try:
            raw = decoder.decompress(payload, limit + 1)
        except zlib.error as exc:
            raise ValueError("Invalid DEFLATE payload") from exc
        if len(raw) > limit or not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
            raise ValueError("Invalid or oversized DEFLATE stream")
    else:
        raw = payload
    if not 2 * unique <= len(raw) <= limit:
        raise ValueError("Invalid decoded payload length")

    mask = generate_circle_mask(size)
    flat_mask = mask.ravel()
    pixel_counts = np.zeros(size * size, dtype=np.uint32)
    offset = identifier = seen_strings = 0

    for k in range(unique):
        delta, offset = read_varint(raw, offset)
        multiplicity, offset = read_varint(raw, offset)
        if (k and delta == 0) or multiplicity == 0:
            raise ValueError("Invalid edge delta or multiplicity")
        identifier += delta
        i, j = edge_pair(identifier, len(nails))
        seen_strings += multiplicity
        if seen_strings > total:
            raise ValueError("Too many decoded strings")
        pixels = raster_indices(nails, i, j, size, flat_mask)
        if not len(pixels):
            raise ValueError("Connection has no pixels inside circle")
        pixel_counts[pixels] += multiplicity

    if offset != len(raw) or seen_strings != total:
        raise ValueError("NS record count mismatch")

    reconstructed = render_counts(pixel_counts, q / 65535).reshape(size, size)
    return reconstructed, {
        "size": size,
        "requested_nail_count": requested,
        "nail_count": len(nails),
        "opacity": q / 65535,
        "string_count": total,
        "unique_connections": unique,
        "ns_deflate": bool(flags & NS_DEFLATE),
        "ns_file_bytes": NS_HEADER.size + payload_size,
    }


def generate_circle_mask(size):
    center = (size - 1) / 2
    radius = center - 1

    yy, xx = np.ogrid[:size, :size]

    return (
        (xx - center) ** 2
        + (yy - center) ** 2
        <= radius ** 2
    )


def load_image(path, size):
    image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)

    if image is None:
        raise ValueError(f"Cannot read image: {path}")

    # Center-crop into a square.
    h, w = image.shape
    side = min(h, w)

    y = (h - side) // 2
    x = (w - side) // 2

    image = image[y:y + side, x:x + side]

    # Resize the image.
    image = cv2.resize(
        image,
        (size, size),
        interpolation=(
            cv2.INTER_AREA
            if side > size
            else cv2.INTER_LINEAR
        ),
    )

    # Set pixels outside the circle to white.
    mask = generate_circle_mask(size)
    image[~mask] = 255

    return image, mask


def generate_nails(size, count):
    """Distribute nails uniformly along the circumference."""

    center = (size - 1) / 2
    radius = center - 1

    angles = np.linspace(
        0,
        2 * np.pi,
        count,
        endpoint=False,
    )

    nails = []

    for theta in angles:
        # Stabilize exact half-pixel ties before rounding to nearest even.
        x = round(round(float(center + radius * np.cos(theta)), 10))
        y = round(round(float(center + radius * np.sin(theta)), 10))

        nails.append((x, y))

    return list(dict.fromkeys(nails))


def generate_candidates(nails, size, mask, min_length=10):
    """Precompute pixel indices for every possible string."""

    candidates = []
    connections = []

    flat_mask = mask.ravel()

    for i in range(len(nails)):
        x1, y1 = nails[i]

        for j in range(i + 1, len(nails)):
            x2, y2 = nails[j]

            distance = np.hypot(x2 - x1, y2 - y1)

            if distance < min_length:
                continue

            indices = raster_indices(nails, i, j, size, flat_mask)

            if len(indices) == 0:
                continue

            candidates.append(indices)
            connections.append((i, j))

    return candidates, connections


def prepare_candidates(candidates):
    """Pad candidate lines for vectorized evaluation."""

    max_length = max(map(len, candidates))

    indices = np.zeros(
        (len(candidates), max_length),
        dtype=np.int32,
    )

    mask = np.zeros(
        (len(candidates), max_length),
        dtype=bool,
    )

    for i, pixels in enumerate(candidates):
        length = len(pixels)

        indices[i, :length] = pixels
        mask[i, :length] = True

    return indices, mask


def evaluate_reconstruction(target, reconstructed, circle_mask):
    """Calculate reconstruction metrics inside the circle."""

    target_float = target.astype(np.float32)
    reconstructed_float = reconstructed.astype(np.float32)

    difference = (
        target_float[circle_mask]
        - reconstructed_float[circle_mask]
    )

    mse = float(np.mean(difference ** 2))

    psnr = (
        float(10 * np.log10(255 ** 2 / mse))
        if mse > 0
        else float("inf")
    )

    _, ssim_map = structural_similarity(
        target,
        reconstructed,
        data_range=255,
        win_size=7,
        full=True,
    )

    # Exclude SSIM windows that overlap the circular boundary.
    ssim_mask = cv2.erode(
        circle_mask.astype(np.uint8),
        np.ones((7, 7), dtype=np.uint8),
    ).astype(bool)

    ssim = float(np.mean(ssim_map[ssim_mask]))

    return mse, psnr, ssim


def generate_string_art(
    image_path,
    output_dir="outputs",
    size=256,
    nail_count=150,
    max_strings=3000,
    opacity=0.15,
    min_length=10,
):
    encode_start = time.perf_counter()
    opacity = quantize_opacity(opacity) / 65535
    nails = validate_geometry(size, nail_count, quantize_opacity(opacity))
    if not 1 <= max_strings <= UINT32_MAX:
        raise ValueError("String budget must be 1..2^32-1")
    if not np.isfinite(min_length) or min_length < 0:
        raise ValueError("Invalid minimum line length")

    # Load and preprocess the target image.
    target, circle_mask = load_image(image_path, size)

    target_float = target.astype(np.float64) / 255.0
    target_flat = target_float.ravel()
    flat_circle_mask = circle_mask.ravel()

    # Initialize a white canvas.
    canvas = np.ones(size * size, dtype=np.float64)
    pixel_counts = np.zeros(size * size, dtype=np.uint32)

    # Generate all possible string connections.
    candidates, connections = generate_candidates(
        nails,
        size,
        circle_mask,
        min_length,
    )

    if not candidates:
        raise ValueError("No valid candidate strings")

    indices, candidate_mask = prepare_candidates(candidates)

    selected_strings = []
    mse_history = []

    print(f"Image dimensions   : {size} x {size}")
    print(f"Nails              : {len(nails)}")
    print(f"Candidate strings  : {len(candidates)}")
    print(f"Maximum strings    : {max_strings}")
    print(f"String opacity     : {opacity}")

    progress = tqdm(
        range(max_strings),
        desc="Generating string art",
    )

    for iteration in progress:
        # Current squared reconstruction error.
        old_error = (canvas - target_flat) ** 2

        # Hypothetical intensity after adding a black string.
        darkened = np.power(1.0 - opacity, pixel_counts + 1)

        # Squared error after darkening.
        new_error = (darkened - target_flat) ** 2

        # Positive values indicate error reduction.
        improvement = old_error - new_error

        # Calculate the total improvement for every candidate.
        scores = np.sum(
            improvement[indices] * candidate_mask,
            axis=1,
        )

        # Select the candidate with the greatest improvement.
        best_index = int(np.argmax(scores))
        best_score = float(scores[best_index])

        # Stop if no candidate can reduce reconstruction error.
        if best_score <= 0:
            print("\nNo further improvement possible.")
            break

        # Draw the selected string.
        pixels = candidates[best_index]

        pixel_counts[pixels] += 1
        canvas[pixels] = darkened[pixels]

        selected_strings.append(
            connections[best_index]
        )

        # Calculate normalized MSE inside the circle.
        mse = float(
            np.mean(
                (
                    canvas[flat_circle_mask]
                    - target_flat[flat_circle_mask]
                ) ** 2
            )
        )

        mse_history.append(mse)

        progress.set_postfix(
            mse=f"{mse:.6f}",
            strings=len(selected_strings),
        )

    # Convert the reconstructed canvas to an 8-bit image.
    reconstructed = render_counts(pixel_counts, opacity).reshape(size, size)

    reconstructed[~circle_mask] = 255

    # Encode the actual binary image, then independently decode it.
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    ns_path = output_dir / "reconstructed.ns"
    codec_stats = encode_ns(ns_path, size, nail_count, opacity, selected_strings)
    encoding_time = time.perf_counter() - encode_start

    decode_start = time.perf_counter()
    decoded, _ = decode_ns(ns_path)
    decoding_time = time.perf_counter() - decode_start

    if not np.array_equal(reconstructed, decoded):
        raise RuntimeError("NS round-trip failed: decoded pixels differ")
    reconstructed = decoded
    mse, psnr, ssim = evaluate_reconstruction(target, reconstructed, circle_mask)

    # Save target and reconstructed images.
    cv2.imwrite(
        str(output_dir / "original.png"),
        target,
    )

    cv2.imwrite(
        str(output_dir / "reconstructed.png"),
        reconstructed,
    )

    # Save side-by-side comparison.
    comparison = np.hstack([
        target,
        reconstructed,
    ])

    cv2.imwrite(
        str(output_dir / "comparison.png"),
        comparison,
    )

    # Visualize nail positions.
    nail_visualization = cv2.cvtColor(
        reconstructed,
        cv2.COLOR_GRAY2BGR,
    )

    for x, y in nails:
        cv2.circle(
            nail_visualization,
            (x, y),
            radius=1,
            color=(0, 0, 255),
            thickness=-1,
        )

    cv2.imwrite(
        str(output_dir / "nails.png"),
        nail_visualization,
    )

    # Save nail and string representation.
    representation = {
        "width": size,
        "height": size,
        "shape": "circle",
        "opacity": opacity,
        "requested_nail_count": nail_count,
        "nails": nails,
        "strings": selected_strings,
    }

    with open(
        output_dir / "representation.json",
        "w",
        encoding="utf-8",
    ) as f:
        json.dump(representation, f)

    # Save reconstruction error history.
    np.save(
        output_dir / "mse_history.npy",
        np.array(mse_history),
    )

    # Save evaluation metrics.
    metrics = {
        "nail_count": len(nails),
        "string_count": len(selected_strings),
        "candidate_count": len(candidates),
        "mse": mse,
        "psnr": psnr if np.isfinite(psnr) else None,
        "ssim": ssim,
        **codec_stats,
        "raw_grayscale_bytes": size * size,
        "compression_ratio": size * size / codec_stats["ns_file_bytes"],
        "bits_per_pixel": 8 * codec_stats["ns_file_bytes"] / (size * size),
        "encoding_time_seconds": encoding_time,
        "decoding_time_seconds": decoding_time,
        "roundtrip_pixel_exact": True,
    }

    with open(
        output_dir / "metrics.json",
        "w",
        encoding="utf-8",
    ) as f:
        json.dump(metrics, f, indent=4)

    print("\nReconstruction results")
    print("-" * 40)
    print(f"Nails   : {len(nails)}")
    print(f"Strings : {len(selected_strings)}")
    print(f"MSE     : {mse:.4f}")
    print(f"PSNR    : {psnr:.4f} dB")
    print(f"SSIM    : {ssim:.4f}")
    print(f"NS file : {ns_path.name} ({codec_stats['ns_file_bytes']:,} bytes)")
    print(f"Ratio   : {metrics['compression_ratio']:.2f}:1 vs raw grayscale")
    print(f"BPP     : {metrics['bits_per_pixel']:.4f}")
    print(f"Encode  : {encoding_time:.3f} s")
    print(f"Decode  : {decoding_time:.3f} s")
    print("Round-trip: pixel-exact")
    print(f"Output  : {output_dir.resolve()}")

    return reconstructed, representation


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Circular string art image reconstruction"
    )

    parser.add_argument("image_path", help="Input image, or .ns file to decode")
    parser.add_argument("--decode", action="store_true", help="Force NS decoding")
    parser.add_argument("--output", help="Decoded image path (decode mode only)")
    parser.add_argument("--output-dir", default="outputs")
    parser.add_argument("--size", type=int, default=256)
    parser.add_argument("--nails", type=int, default=150)
    parser.add_argument("--strings", type=int, default=3000)
    parser.add_argument("--opacity", type=float, default=0.15)
    parser.add_argument("--min-length", type=float, default=10)

    args = parser.parse_args()

    if args.decode or Path(args.image_path).suffix.lower() == ".ns":
        try:
            start = time.perf_counter()
            reconstructed, metadata = decode_ns(args.image_path)
            elapsed = time.perf_counter() - start
            output = Path(args.output or Path(args.output_dir) / "reconstructed.png")
            output.parent.mkdir(parents=True, exist_ok=True)
            if output.resolve() == Path(args.image_path).resolve():
                raise ValueError("Output must not overwrite the NS input")
            if output.suffix.lower() != ".png":
                raise ValueError("Decoder output must be PNG to preserve the decoded pixels")
            if not cv2.imwrite(str(output), reconstructed):
                raise OSError("Cannot write decoded image")
            print(json.dumps(metadata, indent=2))
            print(f"Decode: {elapsed:.3f} s")
            print(f"Saved: {output.resolve()}")
        except (OSError, ValueError, cv2.error) as exc:
            parser.exit(1, f"Error: {exc}\n")
        raise SystemExit(0)

    if args.output:
        parser.error("--output is only available in decode mode")

    if not 0 < args.opacity <= 1:
        parser.error("Opacity must be between 0 and 1")

    if not 16 <= args.size <= MAX_IMAGE_SIZE:
        parser.error(f"Image size must be 16..{MAX_IMAGE_SIZE}")

    if not 3 <= args.nails <= 65535:
        parser.error("Requested nails must be 3..65535")

    if args.strings < 1:
        parser.error("At least 1 string is required")

    if args.min_length < 0:
        parser.error("Minimum line length cannot be negative")

    generate_string_art(
        image_path=args.image_path,
        output_dir=args.output_dir,
        size=args.size,
        nail_count=args.nails,
        max_strings=args.strings,
        opacity=args.opacity,
        min_length=args.min_length,
    )