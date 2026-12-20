# NS image compression experiment

Fixed parameters: 256 × 256 grayscale, circular center crop; 300 requested nails; 3000 maximum strings; opacity 0.1; minimum line length 10 pixels.

All comparison files encode the same 256 × 256 raster within each reference group. JPEG and JPG are the same codec; JPEG quality levels are 95, 75 and 50. PNG compression level is 9.

Different pixels = fraction of unequal intensities × 100. MAE (%) = mean absolute intensity difference / 255 × 100. Quality metrics use the circular region (SSIM excludes boundary windows). File sizes and BPP use the entire square raster. Raw ratio = 65536 / file bytes. NS saving = (1 − NS bytes / comparison bytes) × 100; negative means NS is larger. Infinite PSNR denotes exact reconstruction.

Original-reference results measure lossy approximation. Generated-reference results measure specialized storage and round-trip fidelity. Summary values are arithmetic means per image; an infinite PSNR in any image makes the mean infinite.

## Summary

Completed: 10/10. Pixel-exact round trips: 10/10.

### Original reference (mean)

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1658.7000 | 0.2025 | 39.6092 | 0.0000 | 97.2898 | 10.5914 | 1833.8289 | 15.4981 | 0.4134 |
| JPEG Q95 | 27760.4000 | 3.3887 | 2.3657 | 94.0250 | 73.0800 | 0.5344 | 3.3346 | 42.9077 | 0.9932 |
| JPEG Q75 | 12919.8000 | 1.5771 | 5.0840 | 87.1616 | 87.1820 | 1.8599 | 39.7570 | 32.1849 | 0.9310 |
| JPEG Q50 | 8566.6000 | 1.0457 | 7.6633 | 80.6415 | 89.4461 | 2.6923 | 85.2352 | 28.8597 | 0.8601 |
| PNG | 36964.3000 | 4.5122 | 1.7737 | 95.5149 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated reference (mean)

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1658.7000 | 0.2025 | 39.6092 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 35818.0000 | 4.3723 | 1.8303 | 95.3716 | 78.3304 | 0.5886 | 3.7991 | 42.3341 | 0.9955 |
| JPEG Q75 | 17479.4000 | 2.1337 | 3.7528 | 90.5156 | 94.4139 | 2.6174 | 71.9970 | 29.5652 | 0.9222 |
| JPEG Q50 | 11478.9000 | 1.4012 | 5.7138 | 85.5579 | 96.0647 | 3.8529 | 157.7997 | 26.1663 | 0.8339 |
| PNG | 40706.1000 | 4.9690 | 1.6121 | 95.9249 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

## string-art-preview-2026-12-19 (1).png

Artifacts: `image_0001/`

Original source file: 673159 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1621 | 0.1979 | 40.4294 | 0.0000 | 97.1251 | 10.4422 | 1799.3119 | 15.5797 | 0.3975 |
| JPEG Q95 | 27176 | 3.3174 | 2.4115 | 94.0352 | 73.1504 | 0.5332 | 3.3158 | 42.9249 | 0.9929 |
| JPEG Q75 | 12622 | 1.5408 | 5.1922 | 87.1573 | 86.9555 | 1.8074 | 37.3537 | 32.4075 | 0.9295 |
| JPEG Q50 | 8396 | 1.0249 | 7.8056 | 80.6932 | 89.4939 | 2.6528 | 82.1171 | 28.9865 | 0.8542 |
| PNG | 36708 | 4.4810 | 1.7853 | 95.5841 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1621 | 0.1979 | 40.4294 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 35146 | 4.2903 | 1.8647 | 95.3878 | 78.3169 | 0.5880 | 3.8000 | 42.3330 | 0.9951 |
| JPEG Q75 | 16945 | 2.0685 | 3.8676 | 90.4338 | 94.3418 | 2.5624 | 69.0603 | 29.7385 | 0.9191 |
| JPEG Q50 | 11123 | 1.3578 | 5.8919 | 85.4266 | 95.9365 | 3.6997 | 145.7831 | 26.4937 | 0.8351 |
| PNG | 40217 | 4.9093 | 1.6296 | 95.9694 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1936 |
| candidate_count | 43858 |
| mse | 1799.3119 |
| psnr | 15.5797 |
| ssim | 0.3975 |
| ns_file_bytes | 1621 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1593 |
| varint_payload_bytes | 3880 |
| unique_connections | 1889 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7744 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 40.4294 |
| bits_per_pixel | 0.1979 |
| encoding_time_seconds | 437.8865 |
| decoding_time_seconds | 0.0931 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0001/comparison.png)

![Original format comparison](image_0001/original_comparison.png)

![Generated format comparison](image_0001/generated_comparison.png)

![Absolute original difference](image_0001/difference_original.png)

![Absolute round-trip difference](image_0001/difference_roundtrip.png)

## string-art-preview-2026-12-19 (2).png

Artifacts: `image_0002/`

Original source file: 679182 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1774 | 0.2166 | 36.9425 | 0.0000 | 97.5313 | 10.9527 | 1874.5645 | 15.4018 | 0.4524 |
| JPEG Q95 | 29382 | 3.5867 | 2.2305 | 93.9623 | 73.3575 | 0.5480 | 3.5041 | 42.6851 | 0.9943 |
| JPEG Q75 | 13699 | 1.6722 | 4.7840 | 87.0501 | 87.5408 | 1.9969 | 45.6907 | 31.5325 | 0.9374 |
| JPEG Q50 | 9010 | 1.0999 | 7.2737 | 80.3108 | 89.8403 | 2.8641 | 96.4170 | 28.2893 | 0.8743 |
| PNG | 37788 | 4.6128 | 1.7343 | 95.3054 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1774 | 0.2166 | 36.9425 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 36927 | 4.5077 | 1.7747 | 95.1959 | 78.4722 | 0.5897 | 3.8092 | 42.3225 | 0.9963 |
| JPEG Q75 | 18336 | 2.2383 | 3.5742 | 90.3250 | 94.7241 | 2.7025 | 76.4568 | 29.2966 | 0.9300 |
| JPEG Q50 | 12015 | 1.4667 | 5.4545 | 85.2351 | 96.1854 | 4.0491 | 173.6730 | 25.7335 | 0.8445 |
| PNG | 42561 | 5.1954 | 1.5398 | 95.8319 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1961 |
| candidate_count | 43858 |
| mse | 1874.5645 |
| psnr | 15.4018 |
| ssim | 0.4524 |
| ns_file_bytes | 1774 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1746 |
| varint_payload_bytes | 3972 |
| unique_connections | 1940 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7844 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 36.9425 |
| bits_per_pixel | 0.2166 |
| encoding_time_seconds | 385.6956 |
| decoding_time_seconds | 0.2044 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0002/comparison.png)

![Original format comparison](image_0002/original_comparison.png)

![Generated format comparison](image_0002/generated_comparison.png)

![Absolute original difference](image_0002/difference_original.png)

![Absolute round-trip difference](image_0002/difference_roundtrip.png)

## string-art-preview-2026-12-19 (3).png

Artifacts: `image_0003/`

Original source file: 663884 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1584 | 0.1934 | 41.3737 | 0.0000 | 96.9818 | 10.2107 | 1766.3312 | 15.6601 | 0.4046 |
| JPEG Q95 | 27477 | 3.3541 | 2.3851 | 94.2352 | 73.8831 | 0.5451 | 3.4320 | 42.7754 | 0.9922 |
| JPEG Q75 | 12492 | 1.5249 | 5.2462 | 87.3199 | 87.0291 | 1.8540 | 39.7862 | 32.1335 | 0.9259 |
| JPEG Q50 | 8280 | 1.0107 | 7.9150 | 80.8696 | 89.4939 | 2.6323 | 83.4635 | 28.9158 | 0.8599 |
| PNG | 37023 | 4.5194 | 1.7701 | 95.7216 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1584 | 0.1934 | 41.3737 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 35392 | 4.3203 | 1.8517 | 95.5244 | 78.1357 | 0.5875 | 3.8017 | 42.3311 | 0.9952 |
| JPEG Q75 | 17257 | 2.1066 | 3.7976 | 90.8211 | 94.2661 | 2.6161 | 71.9631 | 29.5597 | 0.9168 |
| JPEG Q50 | 11237 | 1.3717 | 5.8322 | 85.9037 | 96.0221 | 3.8557 | 158.8147 | 26.1219 | 0.8237 |
| PNG | 40971 | 5.0013 | 1.5996 | 96.1339 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 2014 |
| candidate_count | 43858 |
| mse | 1766.3312 |
| psnr | 15.6601 |
| ssim | 0.4046 |
| ns_file_bytes | 1584 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1556 |
| varint_payload_bytes | 3994 |
| unique_connections | 1947 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 8056 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 41.3737 |
| bits_per_pixel | 0.1934 |
| encoding_time_seconds | 489.5214 |
| decoding_time_seconds | 0.2057 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0003/comparison.png)

![Original format comparison](image_0003/original_comparison.png)

![Generated format comparison](image_0003/generated_comparison.png)

![Absolute original difference](image_0003/difference_original.png)

![Absolute round-trip difference](image_0003/difference_roundtrip.png)

## string-art-preview-2026-12-19 (4).png

Artifacts: `image_0004/`

Original source file: 670216 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1691 | 0.2064 | 38.7558 | 0.0000 | 97.0614 | 10.3988 | 1806.3181 | 15.5629 | 0.4204 |
| JPEG Q95 | 27607 | 3.3700 | 2.3739 | 93.8747 | 72.9235 | 0.5330 | 3.3355 | 42.8992 | 0.9926 |
| JPEG Q75 | 12843 | 1.5677 | 5.1029 | 86.8333 | 87.1008 | 1.8475 | 38.9290 | 32.2281 | 0.9261 |
| JPEG Q50 | 8463 | 1.0331 | 7.7438 | 80.0189 | 89.2809 | 2.6972 | 85.6025 | 28.8059 | 0.8510 |
| PNG | 37133 | 4.5328 | 1.7649 | 95.4461 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1691 | 0.2064 | 38.7558 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 36038 | 4.3992 | 1.8185 | 95.3077 | 78.1895 | 0.5874 | 3.7792 | 42.3568 | 0.9956 |
| JPEG Q75 | 17622 | 2.1511 | 3.7190 | 90.4040 | 94.3338 | 2.6467 | 73.5673 | 29.4640 | 0.9204 |
| JPEG Q50 | 11599 | 1.4159 | 5.6501 | 85.4212 | 95.7872 | 3.9138 | 162.8898 | 26.0119 | 0.8270 |
| PNG | 39807 | 4.8593 | 1.6463 | 95.7520 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 2005 |
| candidate_count | 43858 |
| mse | 1806.3181 |
| psnr | 15.5629 |
| ssim | 0.4204 |
| ns_file_bytes | 1691 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1663 |
| varint_payload_bytes | 4043 |
| unique_connections | 1971 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 8020 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 38.7558 |
| bits_per_pixel | 0.2064 |
| encoding_time_seconds | 272.1619 |
| decoding_time_seconds | 0.0519 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0004/comparison.png)

![Original format comparison](image_0004/original_comparison.png)

![Generated format comparison](image_0004/generated_comparison.png)

![Absolute original difference](image_0004/difference_original.png)

![Absolute round-trip difference](image_0004/difference_roundtrip.png)

## string-art-preview-2026-12-19 (5).png

Artifacts: `image_0005/`

Original source file: 662799 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1531 | 0.1869 | 42.8060 | 0.0000 | 97.1052 | 10.2745 | 1833.3138 | 15.4984 | 0.3767 |
| JPEG Q95 | 25206 | 3.0769 | 2.6000 | 93.9260 | 71.5477 | 0.4925 | 2.8465 | 43.5877 | 0.9930 |
| JPEG Q75 | 11857 | 1.4474 | 5.5272 | 87.0878 | 86.1352 | 1.5755 | 28.4607 | 33.5884 | 0.9380 |
| JPEG Q50 | 7956 | 0.9712 | 8.2373 | 80.7567 | 88.7931 | 2.3598 | 64.5120 | 30.0344 | 0.8635 |
| PNG | 35218 | 4.2991 | 1.8609 | 95.6528 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1531 | 0.1869 | 42.8060 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 34794 | 4.2473 | 1.8835 | 95.5998 | 78.5080 | 0.5896 | 3.7966 | 42.3368 | 0.9949 |
| JPEG Q75 | 16560 | 2.0215 | 3.9575 | 90.7548 | 94.4035 | 2.4537 | 62.9510 | 30.1408 | 0.9219 |
| JPEG Q50 | 10987 | 1.3412 | 5.9649 | 86.0653 | 95.9186 | 3.5117 | 130.8494 | 26.9631 | 0.8422 |
| PNG | 38591 | 4.7108 | 1.6982 | 96.0328 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1979 |
| candidate_count | 43858 |
| mse | 1833.3138 |
| psnr | 15.4984 |
| ssim | 0.3767 |
| ns_file_bytes | 1531 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1503 |
| varint_payload_bytes | 4019 |
| unique_connections | 1946 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7916 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 42.8060 |
| bits_per_pixel | 0.1869 |
| encoding_time_seconds | 183.9887 |
| decoding_time_seconds | 0.0647 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0005/comparison.png)

![Original format comparison](image_0005/original_comparison.png)

![Generated format comparison](image_0005/generated_comparison.png)

![Absolute original difference](image_0005/difference_original.png)

![Absolute round-trip difference](image_0005/difference_roundtrip.png)

## string-art-preview-2026-12-19 (6).png

Artifacts: `image_0006/`

Original source file: 679075 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1813 | 0.2213 | 36.1478 | 0.0000 | 97.9314 | 11.3205 | 1906.4556 | 15.3285 | 0.4255 |
| JPEG Q95 | 30204 | 3.6870 | 2.1698 | 93.9975 | 74.0344 | 0.5571 | 3.5856 | 42.5851 | 0.9947 |
| JPEG Q75 | 14205 | 1.7340 | 4.6136 | 87.2369 | 88.3651 | 2.1508 | 51.7593 | 30.9909 | 0.9293 |
| JPEG Q50 | 9298 | 1.1350 | 7.0484 | 80.5012 | 90.0952 | 3.0555 | 106.5935 | 27.8535 | 0.8568 |
| PNG | 38079 | 4.6483 | 1.7211 | 95.2388 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1813 | 0.2213 | 36.1478 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 36821 | 4.4948 | 1.7799 | 95.0762 | 78.4602 | 0.5898 | 3.8085 | 42.3232 | 0.9963 |
| JPEG Q75 | 18364 | 2.2417 | 3.5687 | 90.1274 | 94.9112 | 2.7495 | 79.1597 | 29.1458 | 0.9274 |
| JPEG Q50 | 11957 | 1.4596 | 5.4810 | 84.8373 | 96.5557 | 4.1571 | 181.6063 | 25.5395 | 0.8330 |
| PNG | 42650 | 5.2063 | 1.5366 | 95.7491 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1865 |
| candidate_count | 43858 |
| mse | 1906.4556 |
| psnr | 15.3285 |
| ssim | 0.4255 |
| ns_file_bytes | 1813 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1785 |
| varint_payload_bytes | 3823 |
| unique_connections | 1855 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7460 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 36.1478 |
| bits_per_pixel | 0.2213 |
| encoding_time_seconds | 182.5997 |
| decoding_time_seconds | 0.0552 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0006/comparison.png)

![Original format comparison](image_0006/original_comparison.png)

![Generated format comparison](image_0006/generated_comparison.png)

![Absolute original difference](image_0006/difference_original.png)

![Absolute round-trip difference](image_0006/difference_roundtrip.png)

## string-art-preview-2026-12-19 (7).png

Artifacts: `image_0007/`

Original source file: 668328 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1673 | 0.2042 | 39.1727 | 0.0000 | 97.5731 | 10.6047 | 1843.4951 | 15.4744 | 0.4211 |
| JPEG Q95 | 27478 | 3.3542 | 2.3850 | 93.9115 | 72.8637 | 0.5295 | 3.2678 | 42.9883 | 0.9931 |
| JPEG Q75 | 12798 | 1.5623 | 5.1208 | 86.9276 | 87.2322 | 1.8000 | 37.2617 | 32.4182 | 0.9335 |
| JPEG Q50 | 8569 | 1.0460 | 7.6480 | 80.4761 | 89.3127 | 2.6182 | 80.8370 | 29.0547 | 0.8627 |
| PNG | 36958 | 4.5115 | 1.7733 | 95.4732 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1673 | 0.2042 | 39.1727 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 35851 | 4.3763 | 1.8280 | 95.3335 | 78.6653 | 0.5891 | 3.7887 | 42.3459 | 0.9955 |
| JPEG Q75 | 17487 | 2.1346 | 3.7477 | 90.4329 | 94.5628 | 2.5865 | 70.3551 | 29.6578 | 0.9247 |
| JPEG Q50 | 11581 | 1.4137 | 5.6589 | 85.5539 | 96.1834 | 3.8013 | 154.0462 | 26.2543 | 0.8428 |
| PNG | 41166 | 5.0251 | 1.5920 | 95.9360 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1941 |
| candidate_count | 43858 |
| mse | 1843.4951 |
| psnr | 15.4744 |
| ssim | 0.4211 |
| ns_file_bytes | 1673 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1645 |
| varint_payload_bytes | 3821 |
| unique_connections | 1865 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7764 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 39.1727 |
| bits_per_pixel | 0.2042 |
| encoding_time_seconds | 193.0682 |
| decoding_time_seconds | 0.0619 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0007/comparison.png)

![Original format comparison](image_0007/original_comparison.png)

![Generated format comparison](image_0007/generated_comparison.png)

![Absolute original difference](image_0007/difference_original.png)

![Absolute round-trip difference](image_0007/difference_roundtrip.png)

## string-art-preview-2026-12-19 (8).png

Artifacts: `image_0008/`

Original source file: 668084 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1684 | 0.2056 | 38.9169 | 0.0000 | 97.4417 | 10.8236 | 1859.3425 | 15.4372 | 0.3962 |
| JPEG Q95 | 28261 | 3.4498 | 2.3190 | 94.0413 | 73.2380 | 0.5410 | 3.4288 | 42.7794 | 0.9931 |
| JPEG Q75 | 13207 | 1.6122 | 4.9622 | 87.2492 | 87.8136 | 1.9405 | 42.8659 | 31.8097 | 0.9254 |
| JPEG Q50 | 8747 | 1.0677 | 7.4924 | 80.7477 | 89.4899 | 2.8043 | 92.1458 | 28.4860 | 0.8476 |
| PNG | 37408 | 4.5664 | 1.7519 | 95.4983 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1684 | 0.2056 | 38.9169 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 36147 | 4.4125 | 1.8130 | 95.3412 | 78.0401 | 0.5897 | 3.8304 | 42.2983 | 0.9957 |
| JPEG Q75 | 17674 | 2.1575 | 3.7080 | 90.4719 | 94.3975 | 2.6556 | 74.1091 | 29.4321 | 0.9212 |
| JPEG Q50 | 11670 | 1.4246 | 5.6158 | 85.5698 | 96.2073 | 3.9199 | 162.3375 | 26.0266 | 0.8309 |
| PNG | 42187 | 5.1498 | 1.5535 | 96.0082 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1956 |
| candidate_count | 43858 |
| mse | 1859.3425 |
| psnr | 15.4372 |
| ssim | 0.3962 |
| ns_file_bytes | 1684 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1656 |
| varint_payload_bytes | 3953 |
| unique_connections | 1923 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7824 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 38.9169 |
| bits_per_pixel | 0.2056 |
| encoding_time_seconds | 195.8984 |
| decoding_time_seconds | 0.0563 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0008/comparison.png)

![Original format comparison](image_0008/original_comparison.png)

![Generated format comparison](image_0008/generated_comparison.png)

![Absolute original difference](image_0008/difference_original.png)

![Absolute round-trip difference](image_0008/difference_roundtrip.png)

## string-art-preview-2026-12-19 (9).png

Artifacts: `image_0009/`

Original source file: 669960 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1575 | 0.1923 | 41.6102 | 0.0000 | 97.2764 | 10.3961 | 1819.6383 | 15.5310 | 0.4129 |
| JPEG Q95 | 27294 | 3.3318 | 2.4011 | 94.2295 | 72.8518 | 0.5301 | 3.2869 | 42.9629 | 0.9933 |
| JPEG Q75 | 12683 | 1.5482 | 5.1672 | 87.5818 | 86.7723 | 1.7640 | 35.6869 | 32.6057 | 0.9381 |
| JPEG Q50 | 8520 | 1.0400 | 7.6920 | 81.5141 | 89.4800 | 2.5698 | 77.1097 | 29.2597 | 0.8771 |
| PNG | 36531 | 4.4594 | 1.7940 | 95.6886 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1575 | 0.1923 | 41.6102 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 35489 | 4.3322 | 1.8467 | 95.5620 | 78.5518 | 0.5888 | 3.7919 | 42.3422 | 0.9954 |
| JPEG Q75 | 17133 | 2.0914 | 3.8251 | 90.8072 | 94.2263 | 2.5809 | 69.8988 | 29.6861 | 0.9213 |
| JPEG Q50 | 11298 | 1.3792 | 5.8007 | 86.0595 | 96.0420 | 3.7370 | 147.8527 | 26.4325 | 0.8377 |
| PNG | 40693 | 4.9674 | 1.6105 | 96.1296 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1968 |
| candidate_count | 43858 |
| mse | 1819.6383 |
| psnr | 15.5310 |
| ssim | 0.4129 |
| ns_file_bytes | 1575 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1547 |
| varint_payload_bytes | 3966 |
| unique_connections | 1924 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7872 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 41.6102 |
| bits_per_pixel | 0.1923 |
| encoding_time_seconds | 196.0881 |
| decoding_time_seconds | 0.0975 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0009/comparison.png)

![Original format comparison](image_0009/original_comparison.png)

![Generated format comparison](image_0009/generated_comparison.png)

![Absolute original difference](image_0009/difference_original.png)

![Absolute round-trip difference](image_0009/difference_roundtrip.png)

## string-art-preview-2026-12-19.png

Artifacts: `image_0010/`

Original source file: 671315 bytes (not used as a size baseline).

Full-canvas pixel-exact NS round trip: **True**.

### Original preprocessed image as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1641 | 0.2003 | 39.9366 | 0.0000 | 96.8703 | 10.4898 | 1829.5177 | 15.5074 | 0.4262 |
| JPEG Q95 | 27519 | 3.3593 | 2.3815 | 94.0368 | 72.9494 | 0.5341 | 3.3433 | 42.8891 | 0.9928 |
| JPEG Q75 | 12792 | 1.5615 | 5.1232 | 87.1717 | 86.8758 | 1.8622 | 39.7758 | 32.1346 | 0.9267 |
| JPEG Q50 | 8427 | 1.0287 | 7.7769 | 80.5269 | 89.1813 | 2.6691 | 83.5538 | 28.9111 | 0.8544 |
| PNG | 36797 | 4.4918 | 1.7810 | 95.5404 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Generated string art as reference

| Format | Bytes | BPP | Raw ratio | NS saving (%) | Different pixels (%) | MAE (%) | MSE | PSNR (dB) | SSIM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NS | 1641 | 0.2003 | 39.9366 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |
| JPEG Q95 | 35575 | 4.3427 | 1.8422 | 95.3872 | 77.9645 | 0.5865 | 3.7842 | 42.3510 | 0.9955 |
| JPEG Q75 | 17416 | 2.1260 | 3.7630 | 90.5776 | 93.9715 | 2.6197 | 72.4486 | 29.5305 | 0.9195 |
| JPEG Q50 | 11322 | 1.3821 | 5.7884 | 85.5061 | 95.8091 | 3.8842 | 160.1440 | 26.0857 | 0.8221 |
| PNG | 38218 | 4.6653 | 1.7148 | 95.7062 | 0.0000 | 0.0000 | 0.0000 | ∞ | 1.0000 |

### Encoder diagnostics

| Metric | Value |
| --- | --- |
| nail_count | 300 |
| string_count | 1940 |
| candidate_count | 43858 |
| mse | 1829.5177 |
| psnr | 15.5074 |
| ssim | 0.4262 |
| ns_file_bytes | 1641 |
| ns_header_bytes | 28 |
| ns_payload_bytes | 1613 |
| varint_payload_bytes | 3949 |
| unique_connections | 1918 |
| ns_deflate | True |
| raw_uint16_pair_bytes | 7760 |
| raw_grayscale_bytes | 65536 |
| compression_ratio | 39.9366 |
| bits_per_pixel | 0.2003 |
| encoding_time_seconds | 194.2899 |
| decoding_time_seconds | 0.0638 |
| roundtrip_pixel_exact | True |

### Visual comparisons

![Original, generated and decoded](image_0010/comparison.png)

![Original format comparison](image_0010/original_comparison.png)

![Generated format comparison](image_0010/generated_comparison.png)

![Absolute original difference](image_0010/difference_original.png)

![Absolute round-trip difference](image_0010/difference_roundtrip.png)
