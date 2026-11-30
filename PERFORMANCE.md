# Debar benchmarks: the detail

[Back to the summary](README.md).

> [!WARNING]
> **Synthetic, not representative.** These results scan small synthetic slices written by Debar's own tests,
> not real files. They overstate Debar's lead on some kinds (about 3× on tar and PDF). They are published
> to show the method working; no headline claim rests on them. The race moves to a corpus of real public
> files ([debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus)) as soon as its first version is released.

## Latest run, 2026-11-30

### Provenance

| What | Exactly |
| --- | --- |
| Race code | [dce95c4](https://github.com/debar-security/debar-benchmarks/tree/dce95c4ff3af5a81fac1be625ce6fb33a75aac78) |
| Debar | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e), built in `ghcr.io/mkhanal/debar-toolchain@sha256:66314abde77154874b737df7275bd98d335310ff924edd40d3129a881af3f243` |
| ClamAV (observer image) | `ghcr.io/mkhanal/debar-clamav-observer@sha256:5f3e8f94c79e014d25d92c33a4782d87551de84a46f0dbe5be1106f54921b829`, [package](https://github.com/debar-security/debar-clamav-harness/pkgs/container/debar-clamav-observer), [built from](https://github.com/debar-security/debar-clamav-harness/blob/90a5ffe8d6c1519dd8a59728e958712888d933e8/observer/Dockerfile) |
| ClamAV version and databases | ClamAV 1.5.4/28165/Mon Oct 26 06:27:07 2026; bytecode.cvd version 339, 80 signatures, built 11 Sep 2025 08-29 -0400; daily.cvd version 28165, 355788 signatures, built 26 Oct 2026 06-27 +0000; main.cvd version 63, 3287027 signatures, built 16 Dec 2025 23-18 +0000 |
| Positive control | [harness fixtures at 90a5ffe](https://github.com/debar-security/debar-clamav-harness/tree/90a5ffe8d6c1519dd8a59728e958712888d933e8/fixtures) |
| Corpus | [synthetic slices](https://github.com/debar-security/debar/blob/11ea816b352f0e83f97097b5cc5f378c6b891d9e/acceptance/src/scan_speed.rs), written by Debar's `acceptance` crate at the Debar commit |
| Run | [https://github.com/debar-security/debar-benchmarks/actions/runs/46351687496](https://github.com/debar-security/debar-benchmarks/actions/runs/46351687496) |
| Date | 2026-11-30 |
| Results file | [results/2026-11-30-46351687496.json](results/2026-11-30-46351687496.json) |
| Observer image digest | `sha256:5f3e8f94c79e014d25d92c33a4782d87551de84a46f0dbe5be1106f54921b829` |

### Machine configurations

| | x86_64 | arm64 (aarch64) |
| --- | --- | --- |
| Processor | Intel(R) Xeon(R) 6975P-C | Neoverse-N2 |
| Vendor | GenuineIntel | ARM |
| Processors (nproc) | 4 | 4 |
| Cores per socket | 2 | not reported |
| Threads per core | 2 | 1 |
| Sockets | 1 | - |
| Maximum clock, MHz | not reported | not reported |
| BogoMIPS | 5400.00 | 2000.00 |
| Memory | 15.3 GiB | 15.6 GiB |
| Hypervisor | KVM | not reported |
| Virtualisation | full | not reported |
| Kernel | 7.0.0-1018-aws | 7.0.0-1020-azure |
| Runner image | ubuntu24 20261122.23.1 | ubuntu24-arm64 20261122.193.1 |
| Host operating system | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS |
| Container operating system | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) |
| Docker | 28.0.4 | 28.0.4 |
| Work directory filesystem (corpus, image, databases) | tmpfs | tmpfs |
| ClamAV temporary files filesystem | tmpfs | tmpfs |
| Load average at start | 1.74 0.94 0.37 1/315 159 | 1.83 0.85 0.33 1/271 160 |
| Load average at end | 3.30 3.23 2.37 1/302 25016 | 3.76 3.48 2.55 1/269 28128 |

### Test cases

Corpus: [synthetic slices](https://github.com/debar-security/debar/blob/11ea816b352f0e83f97097b5cc5f378c6b891d9e/acceptance/src/scan_speed.rs), written by Debar's `acceptance` crate at the Debar commit.

Files as scanned on x86_64:

| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| system | programs from /usr/bin of the image Debar is built in | the first 4 MiB of /usr/bin in Debar's toolchain image | 60 | 4.0 MiB | 428 B | 1.2 MiB | generated, no manifest |
| text | plain text | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| html | HTML pages | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| binary | random bytes, which both scanners type as UTF-16BE text, not as binary data | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| pdf | PDF documents | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| ole2 | OLE2 containers in which neither scanner reaches a stream: typing and the container header only | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| tar | tar archives | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |

Files as scanned on arm64 (aarch64):

| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| system | programs from /usr/bin of the image Debar is built in | the first 4 MiB of /usr/bin in Debar's toolchain image | 10 | 4.0 MiB | 66.3 KiB | 1.1 MiB | generated, no manifest |
| text | plain text | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| html | HTML pages | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| binary | random bytes, which both scanners type as UTF-16BE text, not as binary data | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| pdf | PDF documents | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| ole2 | OLE2 containers in which neither scanner reaches a stream: typing and the container header only | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |
| tar | tar archives | synthetic, written by Debar's acceptance crate | 32 | 3.9 MiB | 1.0 KiB | 2.0 MiB | generated, no manifest |

Both scanners also scan a positive control, files that the databases detect, so a check that both found nothing proves nothing is impossible. Detection check, on each runner:

- x86_64, system, text, html, binary, pdf, ole2, tar: 284 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), system, text, html, binary, pdf, ole2, tar: 234 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.

#### Command lines

Race code: [dce95c4](https://github.com/debar-security/debar-benchmarks/tree/dce95c4ff3af5a81fac1be625ce6fb33a75aac78/race). ClamAV's engine switch file, beside its databases: `ARCHIVE:0x40018E DOCUMENT:0x7DD MAIL:0x1` ([parsers-debar-has.cfg](https://github.com/debar-security/debar-benchmarks/blob/dce95c4ff3af5a81fac1be625ce6fb33a75aac78/race/parsers-debar-has.cfg)).

```sh
# ClamAV, one thread: the reference options, then the kind's folder named COPIES times
clamscan --disable-cache --bytecode=no --heuristic-alerts=no --scan-pe=no --scan-elf=no --scan-swf=no --scan-xmldocs=no --scan-hwp3=no --scan-onenote=no --scan-image=no --scan-image-fuzzy-hash=no --max-embeddedpe=1 --max-filesize=100M --max-scansize=400M --max-files=10000 --max-recursion=17 --max-scantime=120000 --tempdir=/tmp/reference-temporary-files -r -d DATABASES FOLDER ...
# Debar, one thread: its defaults, the same limits
debar measure-scan --image IMAGE FOLDER ...
# ClamAV, 4 threads: clamd with this configuration, then one MULTISCAN of a folder of COPIES hard-linked copies
#   Foreground yes MaxThreads 4 DisableCache yes Bytecode no HeuristicAlerts no ScanPE no ScanELF no ScanSWF no ScanXMLDOCS no ScanHWP3 no ScanOneNote no ScanImage no ScanImageFuzzyHash no MaxEmbeddedPE 1 MaxFileSize 100M MaxScanSize 400M MaxFiles 10000 MaxRecursion 17 MaxScanTime 120000
clamdscan --multiscan --no-summary FARM
# Debar, 4 threads
debar measure-scan --image IMAGE --threads 4 FARM
```

### Numbers

Median of the rounds, lowest and highest round in brackets. MiB/s is higher-is-better.

#### x86_64, one thread

![Throughput per kind on x86_64](charts/x86_64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 8.15 (7.92–8.26) | 59.8 (58.8–60.0) | **7.4× faster** (7.2×–7.4×) |
| html | 6.55 (6.37–6.64) | 33.7 (33.6–33.8) | **5.2× faster** (5.1×–5.3×) |
| pdf | 0.63 (0.61–0.65) | 28.5 (28.3–28.7) | **45× faster** (44×–47×) |
| ole2 | 11.2 (10.7–11.5) | 144 (143–145) | **13× faster** (13×–13×) |
| tar | 1.19 (1.16–1.22) | 36.3 (36.2–36.4) | **31× faster** (30×–31×) |
| system | 7.58 (7.41–7.65) | 75.4 (75.0–76.6) | **10× faster** (9.9×–10×) |
| binary | 9.31 (8.58–10.0) | 65.9 (64.9–66.7) | **7.1× faster** (6.7×–7.6×) |

#### x86_64, 4 threads

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 19.0 (19.0–19.2) | 178 (178–179) | **9.4× faster** (9.3×–9.4×) |
| html | 15.3 (15.3–15.4) | 86.4 (85.7–86.7) | **5.6× faster** (5.6×–5.6×) |
| pdf | 1.33 (1.30–1.40) | 82.2 (81.3–82.5) | **62× faster** (59×–63×) |
| ole2 | 26.8 (26.3–27.9) | 405 (401–405) | **15× faster** (15×–15×) |
| tar | 2.60 (2.55–2.64) | 105 (104–105) | **40× faster** (40×–41×) |
| system | 18.5 (17.9–19.0) | 217 (216–217) | **12× faster** (11×–12×) |
| binary | 22.6 (22.0–23.2) | 206 (206–207) | **9.1× faster** (8.9×–9.4×) |

<details><summary>Every round, x86_64</summary>

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 6.849 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | system | ClamAV clamscan | 21 | 4242697 | 18.312 |
| 1 | system | Debar | 189 | 4242697 | 10.194 |
| 1 | text | ClamAV clamscan | 22 | 4079616 | 17.661 |
| 1 | text | Debar | 155 | 4079616 | 10.252 |
| 1 | html | ClamAV clamscan | 17 | 4079616 | 17.230 |
| 1 | html | Debar | 87 | 4079616 | 10.088 |
| 1 | binary | ClamAV clamscan | 25 | 4079616 | 18.189 |
| 1 | binary | Debar | 171 | 4079616 | 10.257 |
| 1 | pdf | ClamAV clamscan | 2 | 4079616 | 19.686 |
| 1 | pdf | Debar | 74 | 4079616 | 10.159 |
| 1 | ole2 | ClamAV clamscan | 29 | 4079616 | 16.769 |
| 1 | ole2 | Debar | 372 | 4079616 | 10.022 |
| 1 | tar | ClamAV clamscan | 3 | 4079616 | 16.449 |
| 1 | tar | Debar | 93 | 4079616 | 9.958 |
| 2 | system | Debar | 189 | 4242697 | 10.142 |
| 2 | system | ClamAV clamscan | 21 | 4242697 | 18.159 |
| 2 | text | Debar | 155 | 4079616 | 10.053 |
| 2 | text | ClamAV clamscan | 22 | 4079616 | 17.353 |
| 2 | html | Debar | 87 | 4079616 | 10.035 |
| 2 | html | ClamAV clamscan | 17 | 4079616 | 16.954 |
| 2 | binary | Debar | 171 | 4079616 | 10.081 |
| 2 | binary | ClamAV clamscan | 25 | 4079616 | 17.314 |
| 2 | pdf | Debar | 74 | 4079616 | 10.092 |
| 2 | pdf | ClamAV clamscan | 2 | 4079616 | 18.805 |
| 2 | ole2 | Debar | 372 | 4079616 | 10.118 |
| 2 | ole2 | ClamAV clamscan | 29 | 4079616 | 16.890 |
| 2 | tar | Debar | 93 | 4079616 | 9.968 |
| 2 | tar | ClamAV clamscan | 3 | 4079616 | 16.658 |
| 3 | system | ClamAV clamscan | 21 | 4242697 | 17.958 |
| 3 | system | Debar | 189 | 4242697 | 9.989 |
| 3 | text | ClamAV clamscan | 22 | 4079616 | 17.342 |
| 3 | text | Debar | 155 | 4079616 | 10.098 |
| 3 | html | ClamAV clamscan | 17 | 4079616 | 16.809 |
| 3 | html | Debar | 87 | 4079616 | 10.053 |
| 3 | binary | ClamAV clamscan | 25 | 4079616 | 17.297 |
| 3 | binary | Debar | 171 | 4079616 | 10.099 |
| 3 | pdf | ClamAV clamscan | 2 | 4079616 | 19.213 |
| 3 | pdf | Debar | 74 | 4079616 | 10.156 |
| 3 | ole2 | ClamAV clamscan | 29 | 4079616 | 17.393 |
| 3 | ole2 | Debar | 372 | 4079616 | 10.074 |
| 3 | tar | ClamAV clamscan | 3 | 4079616 | 16.505 |
| 3 | tar | Debar | 93 | 4079616 | 9.984 |
| 4 | system | Debar | 189 | 4242697 | 10.144 |
| 4 | system | ClamAV clamscan | 21 | 4242697 | 18.060 |
| 4 | text | Debar | 155 | 4079616 | 10.075 |
| 4 | text | ClamAV clamscan | 22 | 4079616 | 17.208 |
| 4 | html | Debar | 87 | 4079616 | 10.014 |
| 4 | html | ClamAV clamscan | 17 | 4079616 | 17.117 |
| 4 | binary | Debar | 171 | 4079616 | 10.098 |
| 4 | binary | ClamAV clamscan | 25 | 4079616 | 16.948 |
| 4 | pdf | Debar | 74 | 4079616 | 10.059 |
| 4 | pdf | ClamAV clamscan | 2 | 4079616 | 19.250 |
| 4 | ole2 | Debar | 372 | 4079616 | 10.003 |
| 4 | ole2 | ClamAV clamscan | 29 | 4079616 | 17.250 |
| 4 | tar | Debar | 93 | 4079616 | 9.949 |
| 4 | tar | ClamAV clamscan | 3 | 4079616 | 16.883 |
| 5 | system | ClamAV clamscan | 21 | 4242697 | 18.047 |
| 5 | system | Debar | 189 | 4242697 | 10.179 |
| 5 | text | ClamAV clamscan | 22 | 4079616 | 17.378 |
| 5 | text | Debar | 155 | 4079616 | 10.092 |
| 5 | html | ClamAV clamscan | 17 | 4079616 | 16.825 |
| 5 | html | Debar | 87 | 4079616 | 10.011 |
| 5 | binary | ClamAV clamscan | 25 | 4079616 | 16.556 |
| 5 | binary | Debar | 171 | 4079616 | 9.983 |
| 5 | pdf | ClamAV clamscan | 2 | 4079616 | 18.822 |
| 5 | pdf | Debar | 74 | 4079616 | 10.040 |
| 5 | ole2 | ClamAV clamscan | 29 | 4079616 | 16.639 |
| 5 | ole2 | Debar | 372 | 4079616 | 10.015 |
| 5 | tar | ClamAV clamscan | 3 | 4079616 | 16.916 |
| 5 | tar | Debar | 93 | 4079616 | 9.960 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.003 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | system | ClamAV clamd | 48 | 4242697 | 10.390 |
| 1 | system | Debar | 537 | 4242697 | 10.036 |
| 1 | text | ClamAV clamd | 49 | 4079616 | 10.013 |
| 1 | text | Debar | 455 | 4079616 | 9.927 |
| 1 | html | ClamAV clamd | 39 | 4079616 | 9.891 |
| 1 | html | Debar | 221 | 4079616 | 9.924 |
| 1 | binary | ClamAV clamd | 57 | 4079616 | 9.799 |
| 1 | binary | Debar | 529 | 4079616 | 9.969 |
| 1 | pdf | ClamAV clamd | 3 | 4079616 | 8.737 |
| 1 | pdf | Debar | 209 | 4079616 | 9.887 |
| 1 | ole2 | ClamAV clamd | 67 | 4079616 | 9.755 |
| 1 | ole2 | Debar | 1038 | 4079616 | 9.965 |
| 1 | tar | ClamAV clamd | 7 | 4079616 | 10.466 |
| 1 | tar | Debar | 268 | 4079616 | 9.897 |
| 2 | system | Debar | 537 | 4242697 | 10.065 |
| 2 | system | ClamAV clamd | 48 | 4242697 | 10.697 |
| 2 | text | Debar | 455 | 4079616 | 9.936 |
| 2 | text | ClamAV clamd | 49 | 4079616 | 10.051 |
| 2 | html | Debar | 221 | 4079616 | 10.035 |
| 2 | html | ClamAV clamd | 39 | 4079616 | 9.912 |
| 2 | binary | Debar | 529 | 4079616 | 9.996 |
| 2 | binary | ClamAV clamd | 57 | 4079616 | 10.098 |
| 2 | pdf | Debar | 209 | 4079616 | 10.002 |
| 2 | pdf | ClamAV clamd | 3 | 4079616 | 8.979 |
| 2 | ole2 | Debar | 1038 | 4079616 | 10.075 |
| 2 | ole2 | ClamAV clamd | 67 | 4079616 | 9.712 |
| 2 | tar | Debar | 268 | 4079616 | 9.984 |
| 2 | tar | ClamAV clamd | 7 | 4079616 | 10.453 |
| 3 | system | ClamAV clamd | 48 | 4242697 | 10.846 |
| 3 | system | Debar | 537 | 4242697 | 10.026 |
| 3 | text | ClamAV clamd | 49 | 4079616 | 9.993 |
| 3 | text | Debar | 455 | 4079616 | 9.939 |
| 3 | html | ClamAV clamd | 39 | 4079616 | 9.892 |
| 3 | html | Debar | 221 | 4079616 | 9.980 |
| 3 | binary | ClamAV clamd | 57 | 4079616 | 9.816 |
| 3 | binary | Debar | 529 | 4079616 | 9.958 |
| 3 | pdf | ClamAV clamd | 3 | 4079616 | 8.767 |
| 3 | pdf | Debar | 209 | 4079616 | 9.890 |
| 3 | ole2 | ClamAV clamd | 67 | 4079616 | 9.358 |
| 3 | ole2 | Debar | 1038 | 4079616 | 9.982 |
| 3 | tar | ClamAV clamd | 7 | 4079616 | 10.496 |
| 3 | tar | Debar | 268 | 4079616 | 9.943 |
| 4 | system | Debar | 537 | 4242697 | 10.030 |
| 4 | system | ClamAV clamd | 48 | 4242697 | 10.486 |
| 4 | text | Debar | 455 | 4079616 | 9.902 |
| 4 | text | ClamAV clamd | 49 | 4079616 | 10.025 |
| 4 | html | Debar | 221 | 4079616 | 9.950 |
| 4 | html | ClamAV clamd | 39 | 4079616 | 9.892 |
| 4 | binary | Debar | 529 | 4079616 | 10.002 |
| 4 | binary | ClamAV clamd | 57 | 4079616 | 9.662 |
| 4 | pdf | Debar | 209 | 4079616 | 9.939 |
| 4 | pdf | ClamAV clamd | 3 | 4079616 | 8.861 |
| 4 | ole2 | Debar | 1038 | 4079616 | 9.980 |
| 4 | ole2 | ClamAV clamd | 67 | 4079616 | 9.906 |
| 4 | tar | Debar | 268 | 4079616 | 9.921 |
| 4 | tar | ClamAV clamd | 7 | 4079616 | 10.315 |
| 5 | system | ClamAV clamd | 48 | 4242697 | 10.206 |
| 5 | system | Debar | 537 | 4242697 | 10.005 |
| 5 | text | ClamAV clamd | 49 | 4079616 | 9.922 |
| 5 | text | Debar | 455 | 4079616 | 9.920 |
| 5 | html | ClamAV clamd | 39 | 4079616 | 9.870 |
| 5 | html | Debar | 221 | 4079616 | 9.958 |
| 5 | binary | ClamAV clamd | 57 | 4079616 | 9.547 |
| 5 | binary | Debar | 529 | 4079616 | 9.938 |
| 5 | pdf | ClamAV clamd | 3 | 4079616 | 8.342 |
| 5 | pdf | Debar | 209 | 4079616 | 9.863 |
| 5 | ole2 | ClamAV clamd | 67 | 4079616 | 9.592 |
| 5 | ole2 | Debar | 1038 | 4079616 | 10.035 |
| 5 | tar | ClamAV clamd | 7 | 4079616 | 10.678 |
| 5 | tar | Debar | 268 | 4079616 | 9.914 |

</details>

#### arm64 (aarch64), one thread

![Throughput per kind on arm64 (aarch64)](charts/aarch64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 6.80 (6.48–7.13) | 63.0 (62.8–63.4) | **9.3× faster** (8.9×–9.7×) |
| html | 4.64 (4.59–4.96) | 26.3 (26.2–26.7) | **5.7× faster** (5.4×–5.7×) |
| pdf | 0.50 (0.47–0.50) | 24.4 (23.8–24.9) | **49× faster** (48×–52×) |
| ole2 | 9.66 (8.64–10.2) | 128 (124–130) | **13× faster** (13×–14×) |
| tar | 0.92 (0.87–0.94) | 32.3 (32.2–32.6) | **35× faster** (35×–37×) |
| system | 12.4 (12.0–13.4) | 107 (105–109) | **8.7× faster** (8.0×–8.8×) |
| binary | 7.60 (7.19–8.23) | 69.9 (69.1–72.0) | **9.1× faster** (8.7×–9.7×) |

#### arm64 (aarch64), 4 threads

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 18.7 (17.9–19.7) | 244 (241–247) | **13× faster** (13×–13×) |
| html | 13.2 (12.7–13.7) | 98.9 (98.7–101) | **7.5× faster** (7.4×–7.7×) |
| pdf | 1.14 (1.12–1.17) | 80.4 (79.6–82.3) | **70× faster** (70×–72×) |
| ole2 | 24.6 (23.8–26.0) | 460 (448–476) | **19× faster** (18×–19×) |
| tar | 2.21 (1.99–2.28) | 108 (103–113) | **51× faster** (49×–52×) |
| system | 32.6 (32.0–37.4) | 392 (387–417) | **12× faster** (11×–12×) |
| binary | 20.6 (20.2–22.4) | 266 (257–273) | **13× faster** (12×–13×) |

<details><summary>Every round, arm64 (aarch64)</summary>

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.412 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | system | ClamAV clamscan | 29 | 4239464 | 16.168 |
| 1 | system | Debar | 260 | 4239464 | 9.842 |
| 1 | text | ClamAV clamscan | 18 | 4079616 | 17.714 |
| 1 | text | Debar | 162 | 4079616 | 10.011 |
| 1 | html | ClamAV clamscan | 12 | 4079616 | 17.223 |
| 1 | html | Debar | 68 | 4079616 | 10.116 |
| 1 | binary | ClamAV clamscan | 21 | 4079616 | 17.641 |
| 1 | binary | Debar | 183 | 4079616 | 10.285 |
| 1 | pdf | ClamAV clamscan | 2 | 4079616 | 22.901 |
| 1 | pdf | Debar | 62 | 4079616 | 9.688 |
| 1 | ole2 | ClamAV clamscan | 27 | 4079616 | 17.661 |
| 1 | ole2 | Debar | 336 | 4079616 | 10.177 |
| 1 | tar | ClamAV clamscan | 3 | 4079616 | 20.094 |
| 1 | tar | Debar | 84 | 4079616 | 10.159 |
| 2 | system | Debar | 260 | 4239464 | 9.679 |
| 2 | system | ClamAV clamscan | 29 | 4239464 | 16.394 |
| 2 | text | Debar | 162 | 4079616 | 9.948 |
| 2 | text | ClamAV clamscan | 18 | 4079616 | 17.238 |
| 2 | html | Debar | 68 | 4079616 | 9.903 |
| 2 | html | ClamAV clamscan | 12 | 4079616 | 16.833 |
| 2 | binary | Debar | 183 | 4079616 | 9.888 |
| 2 | binary | ClamAV clamscan | 21 | 4079616 | 17.336 |
| 2 | pdf | Debar | 62 | 4079616 | 9.999 |
| 2 | pdf | ClamAV clamscan | 2 | 4079616 | 23.293 |
| 2 | ole2 | Debar | 336 | 4079616 | 10.026 |
| 2 | ole2 | ClamAV clamscan | 27 | 4079616 | 17.982 |
| 2 | tar | Debar | 84 | 4079616 | 10.062 |
| 2 | tar | ClamAV clamscan | 3 | 4079616 | 19.865 |
| 3 | system | ClamAV clamscan | 29 | 4239464 | 17.027 |
| 3 | system | Debar | 260 | 4239464 | 9.830 |
| 3 | text | ClamAV clamscan | 18 | 4079616 | 17.629 |
| 3 | text | Debar | 162 | 4079616 | 10.000 |
| 3 | html | ClamAV clamscan | 12 | 4079616 | 17.480 |
| 3 | html | Debar | 68 | 4079616 | 10.071 |
| 3 | binary | ClamAV clamscan | 21 | 4079616 | 18.227 |
| 3 | binary | Debar | 183 | 4079616 | 10.055 |
| 3 | pdf | ClamAV clamscan | 2 | 4079616 | 22.977 |
| 3 | pdf | Debar | 62 | 4079616 | 9.794 |
| 3 | ole2 | ClamAV clamscan | 27 | 4079616 | 18.715 |
| 3 | ole2 | Debar | 336 | 4079616 | 10.363 |
| 3 | tar | ClamAV clamscan | 3 | 4079616 | 20.355 |
| 3 | tar | Debar | 84 | 4079616 | 10.127 |
| 4 | system | Debar | 260 | 4239464 | 9.782 |
| 4 | system | ClamAV clamscan | 29 | 4239464 | 16.891 |
| 4 | text | Debar | 162 | 4079616 | 9.976 |
| 4 | text | ClamAV clamscan | 18 | 4079616 | 17.857 |
| 4 | html | Debar | 68 | 4079616 | 10.017 |
| 4 | html | ClamAV clamscan | 12 | 4079616 | 17.539 |
| 4 | binary | Debar | 183 | 4079616 | 10.191 |
| 4 | binary | ClamAV clamscan | 21 | 4079616 | 18.775 |
| 4 | pdf | Debar | 62 | 4079616 | 10.121 |
| 4 | pdf | ClamAV clamscan | 2 | 4079616 | 23.130 |
| 4 | ole2 | Debar | 336 | 4079616 | 10.102 |
| 4 | ole2 | ClamAV clamscan | 27 | 4079616 | 18.290 |
| 4 | tar | Debar | 84 | 4079616 | 10.012 |
| 4 | tar | ClamAV clamscan | 3 | 4079616 | 19.903 |
| 5 | system | ClamAV clamscan | 29 | 4239464 | 17.150 |
| 5 | system | Debar | 260 | 4239464 | 10.000 |
| 5 | text | ClamAV clamscan | 18 | 4079616 | 18.218 |
| 5 | text | Debar | 162 | 4079616 | 10.041 |
| 5 | html | ClamAV clamscan | 12 | 4079616 | 17.583 |
| 5 | html | Debar | 68 | 4079616 | 10.081 |
| 5 | binary | ClamAV clamscan | 21 | 4079616 | 18.158 |
| 5 | binary | Debar | 183 | 4079616 | 10.307 |
| 5 | pdf | ClamAV clamscan | 2 | 4079616 | 24.113 |
| 5 | pdf | Debar | 62 | 4079616 | 9.894 |
| 5 | ole2 | ClamAV clamscan | 27 | 4079616 | 19.573 |
| 5 | ole2 | Debar | 336 | 4079616 | 10.521 |
| 5 | tar | ClamAV clamscan | 3 | 4079616 | 20.829 |
| 5 | tar | Debar | 84 | 4079616 | 10.108 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | system | ClamAV clamd | 92 | 4239464 | 9.957 |
| 1 | system | Debar | 1014 | 4239464 | 9.841 |
| 1 | text | ClamAV clamd | 50 | 4079616 | 9.883 |
| 1 | text | Debar | 634 | 4079616 | 10.002 |
| 1 | html | ClamAV clamd | 35 | 4079616 | 9.950 |
| 1 | html | Debar | 261 | 4079616 | 10.092 |
| 1 | binary | ClamAV clamd | 58 | 4079616 | 10.090 |
| 1 | binary | Debar | 699 | 4079616 | 9.968 |
| 1 | pdf | ClamAV clamd | 3 | 4079616 | 10.007 |
| 1 | pdf | Debar | 215 | 4079616 | 10.265 |
| 1 | ole2 | ClamAV clamd | 68 | 4079616 | 10.232 |
| 1 | ole2 | Debar | 1229 | 4079616 | 10.055 |
| 1 | tar | ClamAV clamd | 4 | 4079616 | 6.818 |
| 1 | tar | Debar | 285 | 4079616 | 9.792 |
| 2 | system | Debar | 1014 | 4239464 | 9.967 |
| 2 | system | ClamAV clamd | 92 | 4239464 | 10.057 |
| 2 | text | Debar | 634 | 4079616 | 10.001 |
| 2 | text | ClamAV clamd | 50 | 4079616 | 10.118 |
| 2 | html | Debar | 261 | 4079616 | 10.128 |
| 2 | html | ClamAV clamd | 35 | 4079616 | 10.109 |
| 2 | binary | Debar | 699 | 4079616 | 10.201 |
| 2 | binary | ClamAV clamd | 58 | 4079616 | 10.594 |
| 2 | pdf | Debar | 215 | 4079616 | 10.408 |
| 2 | pdf | ClamAV clamd | 3 | 4079616 | 10.174 |
| 2 | ole2 | Debar | 1229 | 4079616 | 10.508 |
| 2 | ole2 | ClamAV clamd | 68 | 4079616 | 11.113 |
| 2 | tar | Debar | 285 | 4079616 | 10.607 |
| 2 | tar | ClamAV clamd | 4 | 4079616 | 7.607 |
| 3 | system | ClamAV clamd | 92 | 4239464 | 11.429 |
| 3 | system | Debar | 1014 | 4239464 | 10.453 |
| 3 | text | ClamAV clamd | 50 | 4079616 | 10.417 |
| 3 | text | Debar | 634 | 4079616 | 10.112 |
| 3 | html | ClamAV clamd | 35 | 4079616 | 10.320 |
| 3 | html | Debar | 261 | 4079616 | 10.272 |
| 3 | binary | ClamAV clamd | 58 | 4079616 | 11.088 |
| 3 | binary | Debar | 699 | 4079616 | 10.285 |
| 3 | pdf | ClamAV clamd | 3 | 4079616 | 10.387 |
| 3 | pdf | Debar | 215 | 4079616 | 10.501 |
| 3 | ole2 | ClamAV clamd | 68 | 4079616 | 10.999 |
| 3 | ole2 | Debar | 1229 | 4079616 | 10.684 |
| 3 | tar | ClamAV clamd | 4 | 4079616 | 7.824 |
| 3 | tar | Debar | 285 | 4079616 | 10.819 |
| 4 | system | Debar | 1014 | 4239464 | 10.600 |
| 4 | system | ClamAV clamd | 92 | 4239464 | 11.611 |
| 4 | text | Debar | 634 | 4079616 | 10.255 |
| 4 | text | ClamAV clamd | 50 | 4079616 | 10.875 |
| 4 | html | Debar | 261 | 4079616 | 10.294 |
| 4 | html | ClamAV clamd | 35 | 4079616 | 10.698 |
| 4 | binary | Debar | 699 | 4079616 | 10.595 |
| 4 | binary | ClamAV clamd | 58 | 4079616 | 11.161 |
| 4 | pdf | Debar | 215 | 4079616 | 10.508 |
| 4 | pdf | ClamAV clamd | 3 | 4079616 | 10.209 |
| 4 | ole2 | Debar | 1229 | 4079616 | 10.389 |
| 4 | ole2 | ClamAV clamd | 68 | 4079616 | 10.742 |
| 4 | tar | Debar | 285 | 4079616 | 9.839 |
| 4 | tar | ClamAV clamd | 4 | 4079616 | 7.034 |
| 5 | system | ClamAV clamd | 92 | 4239464 | 11.454 |
| 5 | system | Debar | 1014 | 4239464 | 10.546 |
| 5 | text | ClamAV clamd | 50 | 4079616 | 10.639 |
| 5 | text | Debar | 634 | 4079616 | 10.113 |
| 5 | html | ClamAV clamd | 35 | 4079616 | 10.489 |
| 5 | html | Debar | 261 | 4079616 | 10.294 |
| 5 | binary | ClamAV clamd | 58 | 4079616 | 10.951 |
| 5 | binary | Debar | 699 | 4079616 | 10.244 |
| 5 | pdf | ClamAV clamd | 3 | 4079616 | 10.264 |
| 5 | pdf | Debar | 215 | 4079616 | 10.160 |
| 5 | ole2 | ClamAV clamd | 68 | 4079616 | 10.187 |
| 5 | ole2 | Debar | 1229 | 4079616 | 10.221 |
| 5 | tar | ClamAV clamd | 4 | 4079616 | 7.060 |
| 5 | tar | Debar | 285 | 4079616 | 10.274 |

</details>

## Reproduce a comparison

- Race code: [debar-benchmarks](https://github.com/debar-security/debar-benchmarks) at [dce95c4](https://github.com/debar-security/debar-benchmarks/tree/dce95c4ff3af5a81fac1be625ce6fb33a75aac78)
- Debar: [debar](https://github.com/debar-security/debar) at [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e), built in [`ghcr.io/mkhanal/debar-toolchain@sha256:66314abde77154874b737df7275bd98d335310ff924edd40d3129a881af3f243`](https://github.com/users/mkhanal/packages/container/package/debar-toolchain)
- ClamAV and its databases: [`ghcr.io/mkhanal/debar-clamav-observer@sha256:5f3e8f94c79e014d25d92c33a4782d87551de84a46f0dbe5be1106f54921b829`](https://github.com/users/mkhanal/packages/container/package/debar-clamav-observer), from [debar-clamav-harness](https://github.com/debar-security/debar-clamav-harness) at [90a5ffe](https://github.com/debar-security/debar-clamav-harness/tree/90a5ffe8d6c1519dd8a59728e958712888d933e8), which also holds the positive control
- Corpus: synthetic slices written by Debar's `acceptance` crate at the Debar commit (the [debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus) corpus replaces them)
- Results file: [`results/2026-11-30-46351687496.json`](results/2026-11-30-46351687496.json), run [46351687496](https://github.com/debar-security/debar-benchmarks/actions/runs/46351687496)

Locally, with git, Python 3 and Docker (the corpus needs Python 3.12):

```sh
git clone https://github.com/debar-security/debar-benchmarks.git && cd debar-benchmarks
race/reproduce results/2026-11-30-46351687496.json ../reproduce-work
```

A quick check on a subset: `KINDS=text,pdf ROUNDS=1 SCAN_SECONDS=2 THREADS=0 race/reproduce results/2026-11-30-46351687496.json ../reproduce-work`.

On GitHub's runners, from a fork of this repository:

```sh
gh workflow run reproduce.yml -R YOUR_ACCOUNT/debar-benchmarks -f results-file=results/2026-11-30-46351687496.json -f runner=ubuntu-24.04
gh workflow run speed-race.yml -R YOUR_ACCOUNT/debar-benchmarks -f debar-ref=11ea816b352f0e83f97097b5cc5f378c6b891d9e \
  -f harness-ref=90a5ffe8d6c1519dd8a59728e958712888d933e8 -f corpus=synthetic -f publish=false
```

`race/reproduce` reads every commit, digest and the corpus from the results file, then:

1. clones the race code, Debar and the harness at the recorded commits;
2. builds Debar's `debar` and `debar-compiler` in the recorded toolchain image (`./in-toolchain cargo build --release --locked`);
3. writes the corpus: the synthetic slices with Debar's `acceptance` crate, or the recorded debar-speed-corpus release, fetched and checked file by file against its manifests and `SHA256SUMS`;
4. builds the positive control with the harness's fixture scripts;
5. runs `race/race`, which starts the recorded observer image with no network and both scanners inside, checks the detections are identical and times the interleaved rounds;
6. writes the machine record and every timing to `WORK_DIRECTORY/output`, and prints its ratios beside the published ones for the same architecture.

A full rerun of the real corpus on one machine takes many hours (the published run splits the kinds over several runners); `KINDS` picks a subset. `OBSERVER_IMAGE` and `DEBAR_TOOLCHAIN_IMAGE` take a copy of the same image under another name. A different machine gives different MiB/s; the ratios are what should agree. The `reproduce.yml` workflow runs the same script on a GitHub runner, and `speed-race.yml` with `publish=false` runs the whole race at the recorded inputs with the race code of the branch it runs on.

## Method

Written for a sceptic. Everything here is in [`race/`](race) and [the workflow](.github/workflows/speed-race.yml); the results file of each run holds every raw timing.

### What is timed

- **Wall time of the scanner's whole process**, from just before it starts to just after it exits, read from bash's `EPOCHREALTIME` (microseconds). For one kind, the scanner is given the kind's folder named many times over (COPIES), enough for several seconds of scanning, so the timer's resolution and process start do not matter.
- **Start and database load are subtracted.** Each round, each scanner also scans an empty folder; the median of those times is subtracted from every timing of that scanner. ClamAV spends about seven seconds loading its databases; Debar maps its compiled image in about a millisecond. Leaving load in would flatter Debar far more than any scan does, so it is taken out.
- **Throughput** is COPIES × the kind's bytes ÷ the remaining seconds, in MiB/s (2²⁰ bytes per second). **Times faster** is Debar's throughput over ClamAV's in the same round, and the published figure is the median of the rounds, with the lowest and highest round beside it.

### Like for like

- **The same signatures.** Both scanners load the same database files, taken from the observer image: ClamAV reads them as shipped; Debar compiles the same files into its image before the race.
- **ClamAV limited to the formats Debar supports today.** ClamAV runs with the parsers Debar lacks turned off, by its options (`--scan-pe=no`, `--scan-elf=no`, `--bytecode=no` and the rest, listed with each run) and an engine switch file beside its databases ([`race/parsers-debar-has.cfg`](race/parsers-debar-has.cfg)). Without this, ClamAV would be doing work Debar does not do, and the ratio would mean nothing.
- **The same limits.** ClamAV is given Debar's default scan limits: 100 MiB per file, 400 MiB per scan, 10,000 files, 17 levels of recursion, 120 seconds of scan time.
- **One thread, one file at a time, no result cache** (`--disable-cache`). Neither scanner remembers a clean file, though every round scans the same files many times.
- **Temporary files on tmpfs.** ClamAV writes what it extracts to a temporary directory; that directory is a tmpfs, so ClamAV is not slowed by a disk. The corpus, the databases and Debar's image are also on tmpfs, and are read once before timing, so neither side waits on a disk.
- **One container, both scanners.** Both run in the same container on the same runner, with no network.

### Identical detections, proved before timing

Before anything is timed, both scanners scan every file of every kind and the positive control asking for every detection (`clamscan --allmatch`, `debar comparison-report --every-match`), and the run stops if any file's set of detection names differs. The positive control is a set of files the databases detect (among them the EICAR test file, alone and inside containers), so "both found nothing" cannot pass for agreement. Every timed scan then checks that it scanned every file it was given and detected exactly the files the check said it would, so neither side can be fast by skipping work.

### Interleaving and spread

The rounds are interleaved: each round times every kind once on each side, and the order of the two sides alternates from round to round, so a runner that slows down part-way through slows both. Three rounds by default. The spread shown is the lowest and highest single round.

### Runners and shards

On the real corpus one pass over every kind costs ClamAV most of an hour, more than one hosted runner's six hours allow for the detection check, the calibration and the rounds together. So each architecture's kinds are split into shards (the fourth column of [`race/kinds-corpus.tsv`](race/kinds-corpus.tsv)), each raced on its own GitHub-hosted runner, a shared virtual machine. Both scanners of a kind always run on the same runner, interleaved, so every ratio compares like with like; different kinds may have run on different processors, and the machine table lists each runner with the kinds it raced.

### Threads

Where a run has a threaded section, ClamAV's daemon `clamd` runs with `MaxThreads` set to the runner's processor count and the same settings as `clamscan`, and is timed for one `clamdscan --multiscan` of a folder holding COPIES hard-linked copies of the kind's files, against `debar measure-scan --threads N` over the same folder. clamd's database load happens once, before timing; the time of the same command over an empty folder is subtracted, as above.

### Why not hyperfine

[hyperfine](https://github.com/sharkdp/hyperfine) is the timing tool most Rust and command-line benchmarks use, and its exported tables are the model for the tables here. It is not used to take the timings because it runs every repetition of one command before starting the next command, so a runner that slows down part-way through would slow one scanner and not the other; this race interleaves the two scanners round by round. It also cannot subtract one command's median time (the empty-folder load) from another's, and it would have to be installed into the observer image, which runs with no network. The race keeps hyperfine's practices that matter here: a warm-up (every file is read once before timing and both scanners scan everything in the detection check), many repetitions, and every raw timing exported.

### Why this chart

A grouped bar chart per architecture, one pair of bars per kind, bars from zero on a linear axis, whiskers from the lowest to the highest round: the form benchmark write-ups in the Rust and systems communities use and readers expect. A logarithmic axis would make ClamAV's bars easier to see but would make bar length meaningless, so the axis stays linear and every bar carries its value. It is SVG written by [`report/render.py`](report/render.py) from the results file, with no plotting library, so the chart is exactly the data. Mermaid charts render on GitHub without an image, but have no error bars.

### What Debar does not yet detect

These are turned off in ClamAV for the race, and are what a user of ClamAV gets that Debar does not yet give:

- Executables: PE and ELF parsing, with Authenticode and icon matching (`--scan-pe=no`, `--scan-elf=no`).
- Signature programs, ClamAV's bytecode signatures (`--bytecode=no`).
- Heuristic alerts (`--heuristic-alerts=no`).
- Flash (SWF), XML documents, Hangul Word Processor, OneNote and images, with image fuzzy hashes (`--scan-swf=no`, `--scan-xmldocs=no`, `--scan-hwp3=no`, `--scan-onenote=no`, `--scan-image=no`, `--scan-image-fuzzy-hash=no`).
- ClamAV's archive, document and mail parsers that Debar does not have, turned off by the switch file. Debar's roadmap lists as not yet built: xz, 7z, RAR, CAB, CPIO and other archives; OLE2 macro readers, the XLM listing and decryption; PDF decryption; normalised scripts and `data:` URIs in web pages.

Debar's own roadmap says what each piece is waiting on.

## Market alternatives

A speed ratio is only honest between scanners that run the same signatures and must find the same detections: otherwise the faster scanner may simply be doing less work, or different work. Nothing below is claimed without a measurement in this repository.

| Scanner | Raced here | Why |
| --- | --- | --- |
| ClamAV `clamscan` | Yes, one thread | Debar reads ClamAV's signature databases unchanged, so both do the same work and the race proves they find the same detections. |
| ClamAV `clamd` | Yes, at equal threads, where a run has a threaded section | The same engine as `clamscan`, kept loaded, scanning many files at once: how most servers run ClamAV. Raced against `debar measure-scan --threads N` at the same thread count. |
| YARA, YARA-X | No | They run YARA rules, not ClamAV databases. A rule set and a ClamAV database look for different things in different ways, so a ratio would compare the rules, not the scanners. |
| Commercial engines (for example Microsoft Defender, Sophos, ESET, Kaspersky, Bitdefender) | No | Their signatures are their own and not published, so neither the work done nor the detections can be made equal; their licences may also restrict publishing benchmarks. |

## History

Every run's results file, never rewritten. Debar against ClamAV, medians of one thread.

| Date | Corpus | Debar | Architecture | Ratio per kind |
| --- | --- | --- | --- | --- |
| [2026-11-30](results/2026-11-30-46351687496.json) | synthetic | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) | x86_64 | text 7.4× faster, html 5.2× faster, pdf 45× faster, ole2 13× faster, tar 31× faster, system 10× faster, binary 7.1× faster |
| [2026-11-30](results/2026-11-30-46351687496.json) | synthetic | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) | aarch64 | text 9.3× faster, html 5.7× faster, pdf 49× faster, ole2 13× faster, tar 35× faster, system 8.7× faster, binary 9.1× faster |
