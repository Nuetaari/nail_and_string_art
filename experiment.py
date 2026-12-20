"""Batch experiment for string_art.py (NS codec version)."""
import argparse
import json
import math
import shutil
import tempfile
from pathlib import Path

import cv2
import numpy as np
from string_art_final import generate_string_art, decode_ns, generate_circle_mask, evaluate_reconstruction

SIZE, NAILS, STRINGS, OPACITY, MIN_LENGTH = 256, 300, 3000, 0.1, 10
FORMATS = [('JPEG Q95', '.jpg', [cv2.IMWRITE_JPEG_QUALITY, 95]),
           ('JPEG Q75', '.jpg', [cv2.IMWRITE_JPEG_QUALITY, 75]),
           ('JPEG Q50', '.jpg', [cv2.IMWRITE_JPEG_QUALITY, 50]),
           ('PNG', '.png', [cv2.IMWRITE_PNG_COMPRESSION, 9])]
EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp', '.webp', '.tif', '.tiff'}


def save(path, image, params=None):
    if not cv2.imwrite(str(path), image, params or []):
        raise OSError(f'Cannot write {path}')


def read(path):
    image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise OSError(f'Cannot read {path}')
    return image


def measure(reference, decoded, mask):
    if reference.shape != decoded.shape:
        raise ValueError('Image dimensions differ')
    diff = np.abs(reference.astype(np.int16) - decoded.astype(np.int16))[mask]
    mse, psnr, ssim = evaluate_reconstruction(reference, decoded, mask)
    return [100 * np.mean(diff != 0), 100 * np.mean(diff) / 255, mse, psnr, ssim]


def row(name, path, reference, decoded, mask, ns_bytes):
    size = path.stat().st_size
    return [name, size, 8 * size / reference.size, reference.size / size,
            100 * (1 - ns_bytes / size), *measure(reference, decoded, mask)]


def fmt(value):
    if isinstance(value, (float, np.floating)):
        return '∞' if math.isinf(value) else f'{value:.4f}'
    return str(value).replace('|', '\\|').replace('\n', ' ')


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                      '| ' + ' | '.join(['---'] * len(headers)) + ' |',
                      *['| ' + ' | '.join(map(fmt, r)) + ' |' for r in rows]])


HEADERS = ['Format', 'Bytes', 'BPP', 'Raw ratio', 'NS saving (%)', 'Different pixels (%)', 'MAE (%)', 'MSE', 'PSNR (dB)', 'SSIM']


def panel(path, items):
    tiles = []
    for label, image in items:
        tile = np.full((SIZE + 34, SIZE, 3), 255, np.uint8)
        tile[34:] = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        cv2.putText(tile, label, (6, 23), cv2.FONT_HERSHEY_SIMPLEX, .52, (0, 0, 0), 1, cv2.LINE_AA)
        tiles.append(tile)
    save(path, np.hstack(tiles))


def compare_formats(reference, decoded_ns, ns_path, folder, mask):
    folder.mkdir(parents=True, exist_ok=True)
    ns_bytes = ns_path.stat().st_size
    rows = [row('NS', ns_path, reference, decoded_ns, mask, ns_bytes)]
    images = []
    for label, extension, params in FORMATS:
        path = folder / (label.lower().replace(' ', '_') + extension)
        save(path, reference, params)
        decoded = read(path)
        rows.append(row(label, path, reference, decoded, mask, ns_bytes))
        images.append((label, decoded))
    return rows, images


def experiment(source, folder):
    folder.mkdir(parents=True, exist_ok=True)
    mask = generate_circle_mask(SIZE)
    # Keep the existing encoder's JSON and NPY diagnostics temporary.
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        generated, representation = generate_string_art(source, output_dir=work,
            size=SIZE, nail_count=NAILS, max_strings=STRINGS, opacity=OPACITY,
            min_length=MIN_LENGTH)
        original = read(work / 'original.png')
        stats = json.loads((work / 'metrics.json').read_text())
        ns_path = folder / 'compressed.ns'
        shutil.copyfile(work / 'reconstructed.ns', ns_path)
    decoded, metadata = decode_ns(ns_path)
    save(folder / 'original.png', original)
    save(folder / 'generated.png', generated)
    save(folder / 'decoded_ns.png', decoded)
    original_rows, original_images = compare_formats(original, decoded, ns_path, folder / 'original_formats', mask)
    generated_rows, generated_images = compare_formats(generated, decoded, ns_path, folder / 'generated_formats', mask)
    panel(folder / 'comparison.png', [('Original', original), ('Generated', generated), ('Decoded NS', decoded)])
    panel(folder / 'original_comparison.png', [('Original', original), ('NS', decoded), *original_images])
    panel(folder / 'generated_comparison.png', [('Generated', generated), ('NS', decoded), *generated_images])
    save(folder / 'difference_original.png', cv2.absdiff(original, decoded))
    save(folder / 'difference_roundtrip.png', cv2.absdiff(generated, decoded))
    exact = np.array_equal(generated, decoded)
    report = [f'## {fmt(source.name)}', f'Artifacts: `{folder.name}/`',
              f'Original source file: {source.stat().st_size} bytes (not used as a size baseline).',
              f'Full-canvas pixel-exact NS round trip: **{exact}**.',
              '### Original preprocessed image as reference', table(HEADERS, original_rows),
              '### Generated string art as reference', table(HEADERS, generated_rows),
              '### Encoder diagnostics', table(['Metric', 'Value'], [(k, v) for k, v in stats.items()]),
              '### Visual comparisons', f'![Original, generated and decoded]({folder.name}/comparison.png)',
              f'![Original format comparison]({folder.name}/original_comparison.png)',
              f'![Generated format comparison]({folder.name}/generated_comparison.png)',
              f'![Absolute original difference]({folder.name}/difference_original.png)',
              f'![Absolute round-trip difference]({folder.name}/difference_roundtrip.png)']
    return '\n\n'.join(report), original_rows, generated_rows, exact


def aggregate(groups):
    rows = []
    for index in range(len(groups[0])):
        entries = [g[index] for g in groups]
        # Infinite PSNR is retained, not replaced with an arbitrary finite value.
        rows.append([entries[0][0], *np.mean(np.array([r[1:] for r in entries], dtype=float), axis=0)])
    return table(HEADERS, rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=Path('input'))
    parser.add_argument('--output', type=Path, default=Path('output'))
    args = parser.parse_args()
    if not args.input.is_dir():
        parser.error('Input directory does not exist')
    if args.input.resolve() == args.output.resolve():
        parser.error('Input and output directories must differ')
    sources = sorted(p for p in args.input.iterdir() if p.is_file() and p.suffix.lower() in EXTENSIONS)
    if not sources:
        parser.error('No supported images found')
    args.output.mkdir(parents=True, exist_ok=True)
    intro = ['# NS image compression experiment',
        f'Fixed parameters: {SIZE} × {SIZE} grayscale, circular center crop; {NAILS} requested nails; {STRINGS} maximum strings; opacity {OPACITY}; minimum line length {MIN_LENGTH} pixels.',
        'All comparison files encode the same 256 × 256 raster within each reference group. JPEG and JPG are the same codec; JPEG quality levels are 95, 75 and 50. PNG compression level is 9.',
        'Different pixels = fraction of unequal intensities × 100. MAE (%) = mean absolute intensity difference / 255 × 100. Quality metrics use the circular region (SSIM excludes boundary windows). File sizes and BPP use the entire square raster. Raw ratio = 65536 / file bytes. NS saving = (1 − NS bytes / comparison bytes) × 100; negative means NS is larger. Infinite PSNR denotes exact reconstruction.',
        'Original-reference results measure lossy approximation. Generated-reference results measure specialized storage and round-trip fidelity. Summary values are arithmetic means per image; an infinite PSNR in any image makes the mean infinite.']
    sections, originals, generated, exacts, failures = [], [], [], [], []
    report_path = args.output / 'results.md'
    def write_report():
        summary = [f'## Summary\n\nCompleted: {len(originals)}/{len(sources)}. Pixel-exact round trips: {sum(exacts)}/{len(exacts)}.']
        if originals:
            summary += ['### Original reference (mean)', aggregate(originals), '### Generated reference (mean)', aggregate(generated)]
        if failures:
            summary += ['### Failed inputs', table(['Image', 'Error'], failures)]
        report_path.write_text('\n\n'.join(intro + summary + sections) + '\n', encoding='utf-8')
    for index, source in enumerate(sources, 1):
        print(f'[{index}/{len(sources)}] {source.name}')
        try:
            section, a, b, exact = experiment(source, args.output / f'image_{index:04d}')
            sections.append(section); originals.append(a); generated.append(b); exacts.append(exact)
        except Exception as exc:
            failures.append((source.name, str(exc)))
            print(f'Failed: {exc}')
        write_report()
    print(f'Report: {report_path.resolve()}')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
