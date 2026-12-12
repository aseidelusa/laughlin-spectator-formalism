# Certificate provenance

The integer factors in `eff14b.json.gz` and `effHalf12a.json.gz` are from Alexander Seidel and Xiang Tang, *Laughlin spectator formalism*, release v0.4-draft, `bosonic_v0/physical_half_gap/gram_next/successor`. Each gzip stream encodes one JSON object with keys `header` and `factors`. These objects are the release's first two JavaScript data declarations. The packaging changed, and all integer entries and row indices are preserved. [Frozen release](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.4-draft)

| Data | SHA-256 of source JavaScript | SHA-256 of packaged data |
|---|---|---|
| eff14b | `c381cf7e88d01c375dda526b9d076640a176485fdb8b5db212f59d27ee00d9e2` | `09d1eb9b2e57d4b0c751ccf091e70b2f696661131c27c6ec6bd9f6c1bd64e693` |
| effHalf12a | `570bded3daa8a994cab3adb43bf907b606944048282bd3a3b9c8ac000b0c8625` | `a0edc412fe0225a5652af0ec9c31d2e6ca1b89503376cedf7e4e7e8e473f956c` |

The finite oscillator part of `checker/gram.py` adapts their independent standard-library verifier `root/exact_physical.py`. The two affine inequalities use the computation of their `root/physical_two_slopes.py`. The adaptation reads plain JSON data, bounds normal-kernel operator norms, checks strict comparison margins, and verifies the spherical bootstrap arithmetic. The source code carries the release's MIT license. The research data carry CC BY 4.0. Both licenses are included in this directory.
