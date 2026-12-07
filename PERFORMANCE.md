# Debar benchmarks: the detail

[Back to the summary](README.md).

## Latest run, 2026-12-07

### Provenance

| What | Exactly |
| --- | --- |
| Race code | [8f4f47f](https://github.com/debar-security/debar-benchmarks/tree/8f4f47f1c58a1166c80476654c8eab5dbdc79f09) |
| Debar | [c04bc51](https://github.com/debar-security/debar/tree/c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b), built in `ghcr.io/debar-security/debar-toolchain@sha256:0fb34cb2b3c52959679c78dadef4d3365f70c3fc7e79fc0d037b371ea0129f0e` |
| ClamAV (observer image) | `ghcr.io/debar-security/debar-clamav-observer@sha256:2b03054759acce91266c05c680f1a13af691f31c4f560df46f1861af02b78f52`, [package](https://github.com/debar-security/debar-clamav-harness/pkgs/container/debar-clamav-observer), [built from](https://github.com/debar-security/debar-clamav-harness/blob/83db69df37ac7ff732e1009e39a6bca761fded63/observer/Dockerfile) |
| ClamAV version and databases | ClamAV 1.5.4/28165/Mon Oct 26 06:27:07 2026; bytecode.cvd version 339, 80 signatures, built 11 Sep 2025 08-29 -0400; daily.cvd version 28165, 355788 signatures, built 26 Oct 2026 06-27 +0000; main.cvd version 63, 3287027 signatures, built 16 Dec 2025 23-18 +0000 |
| Positive control | [harness fixtures at 83db69d](https://github.com/debar-security/debar-clamav-harness/tree/83db69df37ac7ff732e1009e39a6bca761fded63/fixtures) |
| Corpus | [debar-speed-corpus v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1) ([source at 71265e6](https://github.com/debar-security/debar-speed-corpus/tree/71265e64cc74ff66b799aa4d05fac4ae02be53bc), [SHA256SUMS](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/SHA256SUMS), sha256 `cfc54730f9b8afbe7dfd5f0212bbd2ff70b696d934570ac868852384a79ebcc3`, fetched with [`corpus.py` at 0d80dcc](https://github.com/debar-security/debar-speed-corpus/blob/0d80dcc33b10a9ce6ed8ee6d3a4ac54ea65d6ccc/corpus.py)) |
| Run | [https://github.com/debar-security/debar-benchmarks/actions/runs/47857053619](https://github.com/debar-security/debar-benchmarks/actions/runs/47857053619) |
| Date | 2026-12-07 |
| Results file | [results/2026-12-07-47857053619.json](results/2026-12-07-47857053619.json) |
| Observer image digest | `sha256:2b03054759acce91266c05c680f1a13af691f31c4f560df46f1861af02b78f52` |

### Machine configurations

| | x86_64: bzip2 | x86_64: zip, mail | x86_64: text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system | arm64 (aarch64): bzip2 | arm64 (aarch64): zip, mail | arm64 (aarch64): text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system |
| --- | --- | --- | --- | --- | --- | --- |
| Processor | Intel(R) Xeon(R) 6975P-C | Intel(R) Xeon(R) 6975P-C | Intel(R) Xeon(R) 6973P-C | Neoverse-N2 | Neoverse-N2 | Neoverse-V3 |
| Vendor | GenuineIntel | GenuineIntel | GenuineIntel | ARM | ARM | ARM |
| Processors (nproc) | 4 | 4 | 4 | 4 | 4 | 4 |
| Cores per socket | 2 | 2 | 2 | not reported | not reported | not reported |
| Threads per core | 2 | 2 | 2 | 1 | 1 | 1 |
| Sockets | 1 | 1 | 1 | - | - | - |
| Maximum clock, MHz | not reported | not reported | 2600.0000 | not reported | not reported | not reported |
| BogoMIPS | 5400.00 | 5400.00 | 5200.00 | 2000.00 | 2000.00 | 2000.00 |
| Memory | 15.3 GiB | 15.3 GiB | 15.6 GiB | 15.6 GiB | 15.6 GiB | 15.6 GiB |
| Hypervisor | KVM | KVM | Microsoft | not reported | not reported | not reported |
| Virtualisation | full | full | full | not reported | not reported | not reported |
| Kernel | 7.0.0-1018-aws | 7.0.0-1018-aws | 7.0.0-1020-azure | 7.0.0-1020-azure | 7.0.0-1020-azure | 7.0.0-1020-azure |
| Runner image | ubuntu24 20261129.29.1 | ubuntu24 20261129.29.1 | ubuntu24 20261129.29.1 | ubuntu24-arm64 20261129.199.1 | ubuntu24-arm64 20261129.199.1 | ubuntu24-arm64 20261129.199.1 |
| Host operating system | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS |
| Container operating system | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) |
| Docker | 28.0.4 | 28.0.4 | 28.0.4 | 28.0.4 | 28.0.4 | 28.0.4 |
| Work directory filesystem (corpus, image, databases) | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs |
| ClamAV temporary files filesystem | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs |
| Load average at start | 1.49 0.76 0.30 1/312 137 | 0.82 0.50 0.27 1/307 160 | 1.60 0.90 0.36 1/280 155 | 1.65 0.75 0.28 1/281 156 | 0.96 0.61 0.29 1/267 181 | 1.50 0.69 0.26 1/272 146 |
| Load average at end | 3.25 2.97 2.26 1/304 5443 | 3.12 3.01 2.77 1/303 611034 | 3.10 3.08 2.92 1/270 114699 | 2.92 3.00 2.47 1/274 5874 | 3.04 3.02 2.91 1/269 611944 | 3.34 3.11 2.80 1/266 114614 |

### Test cases

Corpus: [debar-speed-corpus v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1) ([source at 71265e6](https://github.com/debar-security/debar-speed-corpus/tree/71265e64cc74ff66b799aa4d05fac4ae02be53bc), [SHA256SUMS](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/SHA256SUMS), sha256 `cfc54730f9b8afbe7dfd5f0212bbd2ff70b696d934570ac868852384a79ebcc3`, fetched with [`corpus.py` at 0d80dcc](https://github.com/debar-security/debar-speed-corpus/blob/0d80dcc33b10a9ce6ed8ee6d3a4ac54ea65d6ccc/corpus.py)).

Files as scanned on x86_64:

| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| bzip2 | upstream source tarballs, .orig.tar.bz2 | Debian 13 trixie (licence `debian-main`) | 206 | 128.4 MiB | 1.3 KiB | 5.8 MiB | [bzip2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/bzip2.tsv) |
| zip | ZIP archives (Deflate) of office documents and PDFs | NapierOne (licence `napierone-ogl`) | 98 | 129.5 MiB | 25.6 KiB | 6.2 MiB | [zip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/zip.tsv) |
| mail | single email messages, RFC 822, no attachments | Enron email corpus (licence `enron-cmu`), built from source | 50410 | 128.0 MiB | 418 B | 251.4 KiB | [mail.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/mail.tsv) |
| text | plain-text documents | govdocs1 (licence `govdocs1`) | 579 | 130.4 MiB | 25 B | 6.0 MiB | [text.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/text.tsv) |
| html | web pages | govdocs1 (licence `govdocs1`) | 2551 | 128.4 MiB | 97 B | 5.4 MiB | [html.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/html.tsv) |
| pdf | PDF documents | govdocs1 (licence `govdocs1`) | 247 | 129.0 MiB | 2.2 KiB | 6.0 MiB | [pdf.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/pdf.tsv) |
| ole2 | Word, Excel and PowerPoint 97-2003 documents | govdocs1 (licence `govdocs1`) | 299 | 128.0 MiB | 9.5 KiB | 6.3 MiB | [ole2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ole2.tsv) |
| gzip | gzip files as found on the web | govdocs1 (licence `govdocs1`) | 285 | 128.5 MiB | 1.4 KiB | 6.0 MiB | [gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/gzip.tsv) |
| ooxml | Word, Excel and PowerPoint 2007+ documents | NapierOne (licence `napierone-ogl`) | 217 | 128.1 MiB | 10.1 KiB | 6.4 MiB | [ooxml.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ooxml.tsv) |
| tar-gzip | upstream source tarballs, .orig.tar.gz | Debian 13 trixie (licence `debian-main`) | 397 | 128.4 MiB | 2.6 KiB | 4.8 MiB | [tar-gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar-gzip.tsv) |
| tar | upstream source tarballs, decompressed | Debian 13 trixie (licence `debian-main`) | 178 | 131.3 MiB | 8.0 KiB | 6.2 MiB | [tar.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar.tsv) |
| system | regular files under /usr of buildpack-deps:trixie, linux/amd64, the same files on every architecture | buildpack-deps:trixie (licence `debian-binaries`), built from source | 4108 | 128.0 MiB | 7 B | 4.7 MiB | [system.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/system.tsv) |

Files as scanned on arm64 (aarch64):

| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| bzip2 | upstream source tarballs, .orig.tar.bz2 | Debian 13 trixie (licence `debian-main`) | 206 | 128.4 MiB | 1.3 KiB | 5.8 MiB | [bzip2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/bzip2.tsv) |
| zip | ZIP archives (Deflate) of office documents and PDFs | NapierOne (licence `napierone-ogl`) | 98 | 129.5 MiB | 25.6 KiB | 6.2 MiB | [zip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/zip.tsv) |
| mail | single email messages, RFC 822, no attachments | Enron email corpus (licence `enron-cmu`), built from source | 50410 | 128.0 MiB | 418 B | 251.4 KiB | [mail.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/mail.tsv) |
| text | plain-text documents | govdocs1 (licence `govdocs1`) | 579 | 130.4 MiB | 25 B | 6.0 MiB | [text.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/text.tsv) |
| html | web pages | govdocs1 (licence `govdocs1`) | 2551 | 128.4 MiB | 97 B | 5.4 MiB | [html.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/html.tsv) |
| pdf | PDF documents | govdocs1 (licence `govdocs1`) | 247 | 129.0 MiB | 2.2 KiB | 6.0 MiB | [pdf.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/pdf.tsv) |
| ole2 | Word, Excel and PowerPoint 97-2003 documents | govdocs1 (licence `govdocs1`) | 299 | 128.0 MiB | 9.5 KiB | 6.3 MiB | [ole2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ole2.tsv) |
| gzip | gzip files as found on the web | govdocs1 (licence `govdocs1`) | 285 | 128.5 MiB | 1.4 KiB | 6.0 MiB | [gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/gzip.tsv) |
| ooxml | Word, Excel and PowerPoint 2007+ documents | NapierOne (licence `napierone-ogl`) | 217 | 128.1 MiB | 10.1 KiB | 6.4 MiB | [ooxml.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ooxml.tsv) |
| tar-gzip | upstream source tarballs, .orig.tar.gz | Debian 13 trixie (licence `debian-main`) | 397 | 128.4 MiB | 2.6 KiB | 4.8 MiB | [tar-gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar-gzip.tsv) |
| tar | upstream source tarballs, decompressed | Debian 13 trixie (licence `debian-main`) | 178 | 131.3 MiB | 8.0 KiB | 6.2 MiB | [tar.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar.tsv) |
| system | regular files under /usr of buildpack-deps:trixie, linux/amd64, the same files on every architecture | buildpack-deps:trixie (licence `debian-binaries`), built from source | 4108 | 128.0 MiB | 7 B | 4.7 MiB | [system.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/system.tsv) |

Each source's licence, and why `mail` and `system` are built from their sources rather than redistributed: [the corpus README at 71265e6](https://github.com/debar-security/debar-speed-corpus/blob/71265e64cc74ff66b799aa4d05fac4ae02be53bc/README.md#sources-and-licences).

Both scanners also scan a positive control, files that the databases detect, so a check that both found nothing proves nothing is impossible. Detection check, on each runner:

- x86_64, bzip2: 238 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- x86_64, zip, mail: 50540 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 26 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- x86_64, text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: 8893 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), bzip2: 238 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), zip, mail: 50540 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 26 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: 8893 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.

#### Command lines

Race code: [8f4f47f](https://github.com/debar-security/debar-benchmarks/tree/8f4f47f1c58a1166c80476654c8eab5dbdc79f09/race). ClamAV's engine switch file, beside its databases: `ARCHIVE:0x40018E DOCUMENT:0x7DD MAIL:0x1 PE:0x10` ([parsers-debar-has.cfg](https://github.com/debar-security/debar-benchmarks/blob/8f4f47f1c58a1166c80476654c8eab5dbdc79f09/race/parsers-debar-has.cfg)).

```sh
# ClamAV, one thread: the reference options, then the kind's folder named COPIES times
clamscan --disable-cache --bytecode=no --heuristic-alerts=no --scan-elf=no --scan-swf=no --scan-xmldocs=no --scan-hwp3=no --scan-onenote=no --scan-image=no --scan-image-fuzzy-hash=no --max-embeddedpe=1 --max-filesize=100M --max-scansize=400M --max-files=10000 --max-recursion=17 --max-scantime=120000 --tempdir=/tmp/reference-temporary-files -r -d DATABASES FOLDER ...
# Debar, one thread: its defaults, the same limits
debar measure-scan --image IMAGE FOLDER ...
# ClamAV, 4 threads: clamd with this configuration, then one MULTISCAN of a folder of COPIES hard-linked copies
#   Foreground yes MaxThreads 4 DisableCache yes Bytecode no HeuristicAlerts no ScanPE yes ScanELF no ScanSWF no ScanXMLDOCS no ScanHWP3 no ScanOneNote no ScanImage no ScanImageFuzzyHash no MaxEmbeddedPE 1 MaxFileSize 100M MaxScanSize 400M MaxFiles 10000 MaxRecursion 17 MaxScanTime 120000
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
| text | 8.82 (7.90–9.39) | 46.4 (44.0–50.2) | **5.3× faster** (5.3×–5.6×) |
| html | 4.11 (3.94–4.68) | 23.1 (22.8–24.5) | **5.6× faster** (5.2×–5.8×) |
| pdf | 0.80 (0.79–0.86) | 16.7 (16.5–18.1) | **21× faster** (21×–21×) |
| ole2 | 2.42 (2.38–2.51) | 52.1 (50.8–54.7) | **22× faster** (21×–22×) |
| gzip | 1.52 (1.50–1.58) | 15.6 (15.2–16.5) | **10× faster** (10×–10×) |
| ooxml | 0.74 (0.72–0.75) | 16.8 (16.8–17.8) | **24× faster** (23×–24×) |
| zip | 0.37 (0.37–0.38) | 7.24 (7.19–7.33) | **19× faster** (19×–19×) |
| tar-gzip | 0.38 (0.37–0.38) | 5.78 (5.66–6.12) | **15× faster** (15×–16×) |
| tar | 1.20 (1.14–1.26) | 22.7 (22.1–24.0) | **19× faster** (19×–19×) |
| bzip2 | 0.28 (0.28–0.28) | 2.61 (2.61–2.62) | **9.3× faster** (9.3×–9.3×) |
| mail | 0.17 (0.17–0.17) | 7.32 (7.32–7.40) | **43× faster** (42×–43×) |
| system | 3.07 (3.00–3.25) | 39.1 (38.3–41.0) | **13× faster** (13×–13×) |

#### x86_64, 4 threads

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 21.7 (21.4–22.1) | 135 (133–136) | **6.2× faster** (6.2×–6.3×) |
| html | 10.9 (10.9–11.3) | 68.0 (67.5–68.5) | **6.2× faster** (6.0×–6.3×) |
| pdf | 1.97 (1.95–2.05) | 49.4 (48.8–49.6) | **25× faster** (24×–25×) |
| ole2 | 5.71 (5.70–5.83) | 159 (148–161) | **28× faster** (25×–28×) |
| gzip | 2.09 (2.06–2.11) | 43.1 (40.0–43.4) | **21× faster** (19×–21×) |
| ooxml | 1.88 (1.83–1.90) | 50.7 (50.3–54.1) | **28× faster** (27×–28×) |
| zip | 0.85 (0.84–0.85) | 18.6 (18.6–18.6) | **22× faster** (22×–22×) |
| tar-gzip | 0.93 (0.92–0.94) | 16.0 (15.8–16.2) | **17× faster** (17×–17×) |
| tar | 3.00 (2.95–3.03) | 67.0 (65.4–67.2) | **22× faster** (22×–23×) |
| bzip2 | 0.65 (0.65–0.65) | 6.04 (6.04–6.08) | **9.3× faster** (9.3×–9.4×) |
| mail | 0.40 (0.39–0.40) | 19.5 (19.5–19.6) | **49× faster** (49×–49×) |
| system | 8.12 (7.92–8.15) | 118 (114–119) | **15× faster** (14×–15×) |

<details><summary>Every round, x86_64</summary>

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 6.926 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamscan | 1 | 134630997 | 465.158 |
| 1 | bzip2 | Debar | 1 | 134630997 | 49.065 |
| 2 | bzip2 | Debar | 1 | 134630997 | 49.111 |
| 2 | bzip2 | ClamAV clamscan | 1 | 134630997 | 464.239 |
| 3 | bzip2 | ClamAV clamscan | 1 | 134630997 | 464.471 |
| 3 | bzip2 | Debar | 1 | 134630997 | 49.104 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 6.801 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamscan | 1 | 135809906 | 354.372 |
| 1 | zip | Debar | 1 | 135809906 | 18.020 |
| 1 | mail | ClamAV clamscan | 1 | 134218107 | 759.052 |
| 1 | mail | Debar | 1 | 134218107 | 17.308 |
| 2 | zip | Debar | 1 | 135809906 | 17.889 |
| 2 | zip | ClamAV clamscan | 1 | 135809906 | 352.837 |
| 2 | mail | Debar | 1 | 134218107 | 17.499 |
| 2 | mail | ClamAV clamscan | 1 | 134218107 | 759.553 |
| 3 | zip | ClamAV clamscan | 1 | 135809906 | 350.232 |
| 3 | zip | Debar | 1 | 135809906 | 17.674 |
| 3 | mail | ClamAV clamscan | 1 | 134218107 | 746.970 |
| 3 | mail | Debar | 1 | 134218107 | 17.488 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.080 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamscan | 1 | 136714813 | 20.958 |
| 1 | text | Debar | 4 | 136714813 | 10.392 |
| 1 | html | ClamAV clamscan | 1 | 134606187 | 34.492 |
| 1 | html | Debar | 2 | 134606187 | 10.470 |
| 1 | pdf | ClamAV clamscan | 1 | 135291123 | 157.674 |
| 1 | pdf | Debar | 2 | 135291123 | 14.238 |
| 1 | ole2 | ClamAV clamscan | 1 | 134239741 | 58.035 |
| 1 | ole2 | Debar | 5 | 134239741 | 11.693 |
| 1 | gzip | ClamAV clamscan | 1 | 134734357 | 88.350 |
| 1 | gzip | Debar | 2 | 134734357 | 15.563 |
| 1 | ooxml | ClamAV clamscan | 1 | 134306773 | 186.045 |
| 1 | ooxml | Debar | 2 | 134306773 | 15.216 |
| 1 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 350.787 |
| 1 | tar-gzip | Debar | 1 | 134639571 | 22.707 |
| 1 | tar | ClamAV clamscan | 1 | 137692672 | 122.741 |
| 1 | tar | Debar | 2 | 137692672 | 11.868 |
| 1 | system | ClamAV clamscan | 1 | 134267211 | 49.808 |
| 1 | system | Debar | 4 | 134267211 | 13.391 |
| 2 | text | Debar | 4 | 136714813 | 11.851 |
| 2 | text | ClamAV clamscan | 1 | 136714813 | 23.580 |
| 2 | html | Debar | 2 | 134606187 | 11.264 |
| 2 | html | ClamAV clamscan | 1 | 134606187 | 39.644 |
| 2 | pdf | Debar | 2 | 135291123 | 15.620 |
| 2 | pdf | ClamAV clamscan | 1 | 135291123 | 167.940 |
| 2 | ole2 | Debar | 5 | 134239741 | 12.603 |
| 2 | ole2 | ClamAV clamscan | 1 | 134239741 | 60.971 |
| 2 | gzip | Debar | 2 | 134734357 | 16.857 |
| 2 | gzip | ClamAV clamscan | 1 | 134734357 | 91.498 |
| 2 | ooxml | Debar | 2 | 134306773 | 14.416 |
| 2 | ooxml | ClamAV clamscan | 1 | 134306773 | 177.549 |
| 2 | tar-gzip | Debar | 1 | 134639571 | 22.235 |
| 2 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 345.507 |
| 2 | tar | Debar | 2 | 137692672 | 11.551 |
| 2 | tar | ClamAV clamscan | 1 | 137692672 | 116.482 |
| 2 | system | Debar | 4 | 134267211 | 13.091 |
| 2 | system | ClamAV clamscan | 1 | 134267211 | 48.768 |
| 3 | text | ClamAV clamscan | 1 | 136714813 | 21.858 |
| 3 | text | Debar | 4 | 136714813 | 11.245 |
| 3 | html | ClamAV clamscan | 1 | 134606187 | 38.347 |
| 3 | html | Debar | 2 | 134606187 | 11.131 |
| 3 | pdf | ClamAV clamscan | 1 | 135291123 | 170.192 |
| 3 | pdf | Debar | 2 | 135291123 | 15.470 |
| 3 | ole2 | ClamAV clamscan | 1 | 134239741 | 59.949 |
| 3 | ole2 | Debar | 5 | 134239741 | 12.291 |
| 3 | gzip | ClamAV clamscan | 1 | 134734357 | 92.467 |
| 3 | gzip | Debar | 2 | 134734357 | 16.499 |
| 3 | ooxml | ClamAV clamscan | 1 | 134306773 | 179.085 |
| 3 | ooxml | Debar | 2 | 134306773 | 15.248 |
| 3 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 340.990 |
| 3 | tar-gzip | Debar | 1 | 134639571 | 20.985 |
| 3 | tar | ClamAV clamscan | 1 | 137692672 | 111.599 |
| 3 | tar | Debar | 2 | 137692672 | 10.932 |
| 3 | system | ClamAV clamscan | 1 | 134267211 | 46.539 |
| 3 | system | Debar | 4 | 134267211 | 12.489 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.003 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamd | 1 | 134630997 | 198.300 |
| 1 | bzip2 | Debar | 1 | 134630997 | 21.248 |
| 2 | bzip2 | Debar | 1 | 134630997 | 21.257 |
| 2 | bzip2 | ClamAV clamd | 1 | 134630997 | 198.758 |
| 3 | bzip2 | ClamAV clamd | 1 | 134630997 | 196.908 |
| 3 | bzip2 | Debar | 1 | 134630997 | 21.117 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.003 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamd | 1 | 135809906 | 152.360 |
| 1 | zip | Debar | 2 | 135809906 | 13.950 |
| 1 | mail | ClamAV clamd | 1 | 134218107 | 325.621 |
| 1 | mail | Debar | 2 | 134218107 | 13.161 |
| 2 | zip | Debar | 2 | 135809906 | 13.952 |
| 2 | zip | ClamAV clamd | 1 | 135809906 | 153.293 |
| 2 | mail | Debar | 2 | 134218107 | 13.138 |
| 2 | mail | ClamAV clamd | 1 | 134218107 | 323.593 |
| 3 | zip | ClamAV clamd | 1 | 135809906 | 151.991 |
| 3 | zip | Debar | 2 | 135809906 | 13.948 |
| 3 | mail | ClamAV clamd | 1 | 134218107 | 323.329 |
| 3 | mail | Debar | 2 | 134218107 | 13.073 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.003 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamd | 2 | 136714813 | 12.171 |
| 1 | text | Debar | 11 | 136714813 | 10.641 |
| 1 | html | ClamAV clamd | 1 | 134606187 | 11.791 |
| 1 | html | Debar | 6 | 134606187 | 11.416 |
| 1 | pdf | ClamAV clamd | 1 | 135291123 | 66.220 |
| 1 | pdf | Debar | 4 | 135291123 | 10.568 |
| 1 | ole2 | ClamAV clamd | 1 | 134239741 | 21.954 |
| 1 | ole2 | Debar | 12 | 134239741 | 10.387 |
| 1 | gzip | ClamAV clamd | 1 | 134734357 | 62.426 |
| 1 | gzip | Debar | 4 | 134734357 | 12.839 |
| 1 | ooxml | ClamAV clamd | 1 | 134306773 | 70.186 |
| 1 | ooxml | Debar | 4 | 134306773 | 10.103 |
| 1 | tar-gzip | ClamAV clamd | 1 | 134639571 | 140.096 |
| 1 | tar-gzip | Debar | 2 | 134639571 | 16.229 |
| 1 | tar | ClamAV clamd | 1 | 137692672 | 43.816 |
| 1 | tar | Debar | 6 | 137692672 | 12.041 |
| 1 | system | ClamAV clamd | 1 | 134267211 | 16.168 |
| 1 | system | Debar | 10 | 134267211 | 10.880 |
| 2 | text | Debar | 11 | 136714813 | 10.747 |
| 2 | text | ClamAV clamd | 2 | 136714813 | 12.038 |
| 2 | html | Debar | 6 | 134606187 | 11.244 |
| 2 | html | ClamAV clamd | 1 | 134606187 | 11.769 |
| 2 | pdf | Debar | 4 | 135291123 | 10.444 |
| 2 | pdf | ClamAV clamd | 1 | 135291123 | 65.567 |
| 2 | ole2 | Debar | 12 | 134239741 | 9.527 |
| 2 | ole2 | ClamAV clamd | 1 | 134239741 | 22.460 |
| 2 | gzip | Debar | 4 | 134734357 | 11.930 |
| 2 | gzip | ClamAV clamd | 1 | 134734357 | 61.426 |
| 2 | ooxml | Debar | 4 | 134306773 | 10.194 |
| 2 | ooxml | ClamAV clamd | 1 | 134306773 | 68.128 |
| 2 | tar-gzip | Debar | 2 | 134639571 | 15.818 |
| 2 | tar-gzip | ClamAV clamd | 1 | 134639571 | 136.751 |
| 2 | tar | Debar | 6 | 137692672 | 11.726 |
| 2 | tar | ClamAV clamd | 1 | 137692672 | 43.372 |
| 2 | system | Debar | 10 | 134267211 | 10.806 |
| 2 | system | ClamAV clamd | 1 | 134267211 | 15.721 |
| 3 | text | ClamAV clamd | 2 | 136714813 | 11.796 |
| 3 | text | Debar | 11 | 136714813 | 10.540 |
| 3 | html | ClamAV clamd | 1 | 134606187 | 11.395 |
| 3 | html | Debar | 6 | 134606187 | 11.327 |
| 3 | pdf | ClamAV clamd | 1 | 135291123 | 63.082 |
| 3 | pdf | Debar | 4 | 135291123 | 10.412 |
| 3 | ole2 | ClamAV clamd | 1 | 134239741 | 22.431 |
| 3 | ole2 | Debar | 12 | 134239741 | 9.685 |
| 3 | gzip | ClamAV clamd | 1 | 134734357 | 61.032 |
| 3 | gzip | Debar | 4 | 134734357 | 11.840 |
| 3 | ooxml | ClamAV clamd | 1 | 134306773 | 67.477 |
| 3 | ooxml | Debar | 4 | 134306773 | 9.474 |
| 3 | tar-gzip | ClamAV clamd | 1 | 134639571 | 137.568 |
| 3 | tar-gzip | Debar | 2 | 134639571 | 16.037 |
| 3 | tar | ClamAV clamd | 1 | 137692672 | 44.556 |
| 3 | tar | Debar | 6 | 137692672 | 11.755 |
| 3 | system | ClamAV clamd | 1 | 134267211 | 15.781 |
| 3 | system | Debar | 10 | 134267211 | 11.231 |

</details>

#### arm64 (aarch64), one thread

![Throughput per kind on arm64 (aarch64)](charts/aarch64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 9.97 (9.92–10.1) | 53.5 (53.2–53.8) | **5.4× faster** (5.3×–5.4×) |
| html | 5.33 (5.02–5.49) | 26.4 (26.3–26.5) | **4.9× faster** (4.8×–5.2×) |
| pdf | 0.98 (0.97–0.99) | 18.9 (18.9–19.2) | **19× faster** (19×–19×) |
| ole2 | 2.74 (2.72–2.74) | 62.0 (61.9–62.4) | **23× faster** (23×–23×) |
| gzip | 1.78 (1.77–1.79) | 17.3 (17.2–17.5) | **9.7× faster** (9.7×–9.8×) |
| ooxml | 0.86 (0.86–0.86) | 20.5 (20.5–20.9) | **24× faster** (24×–24×) |
| zip | 0.29 (0.28–0.29) | 6.25 (6.20–6.30) | **22× faster** (21×–23×) |
| tar-gzip | 0.45 (0.43–0.45) | 6.80 (6.69–6.81) | **15× faster** (15×–15×) |
| tar | 1.44 (1.43–1.45) | 26.9 (26.8–27.1) | **19× faster** (19×–19×) |
| bzip2 | 0.19 (0.18–0.19) | 2.23 (2.22–2.27) | **12× faster** (12×–12×) |
| mail | 0.12 (0.12–0.12) | 5.57 (5.53–5.69) | **48× faster** (45×–48×) |
| system | 3.51 (3.46–3.69) | 45.8 (45.7–46.0) | **13× faster** (12×–13×) |

#### arm64 (aarch64), 4 threads

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 29.9 (29.8–30.1) | 214 (214–215) | **7.1× faster** (7.1×–7.2×) |
| html | 15.8 (15.6–15.8) | 105 (105–105) | **6.7× faster** (6.6×–6.7×) |
| pdf | 2.82 (2.81–2.83) | 75.0 (75.0–75.2) | **27× faster** (27×–27×) |
| ole2 | 7.92 (7.84–8.04) | 248 (247–249) | **31× faster** (31×–32×) |
| gzip | 2.48 (2.48–2.49) | 59.6 (59.4–59.7) | **24× faster** (24×–24×) |
| ooxml | 2.52 (2.50–2.54) | 83.4 (82.4–83.5) | **33× faster** (33×–33×) |
| zip | 0.77 (0.77–0.80) | 21.1 (20.5–21.1) | **27× faster** (26×–27×) |
| tar-gzip | 1.27 (1.27–1.28) | 23.9 (23.9–23.9) | **19× faster** (19×–19×) |
| tar | 4.15 (4.09–4.15) | 107 (106–107) | **26× faster** (26×–26×) |
| bzip2 | 0.53 (0.52–0.53) | 6.11 (6.06–6.12) | **12× faster** (11×–12×) |
| mail | 0.34 (0.33–0.35) | 19.2 (19.1–19.8) | **57× faster** (55×–58×) |
| system | 11.0 (11.0–11.1) | 183 (183–183) | **17× faster** (16×–17×) |

<details><summary>Every round, arm64 (aarch64)</summary>

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.892 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamscan | 1 | 134630997 | 702.263 |
| 1 | bzip2 | Debar | 1 | 134630997 | 56.479 |
| 2 | bzip2 | Debar | 1 | 134630997 | 57.554 |
| 2 | bzip2 | ClamAV clamscan | 1 | 134630997 | 672.009 |
| 3 | bzip2 | ClamAV clamscan | 1 | 134630997 | 683.261 |
| 3 | bzip2 | Debar | 1 | 134630997 | 57.929 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.789 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamscan | 1 | 135809906 | 453.659 |
| 1 | zip | Debar | 1 | 135809906 | 20.736 |
| 1 | mail | ClamAV clamscan | 1 | 134218107 | 1089.527 |
| 1 | mail | Debar | 1 | 134218107 | 22.516 |
| 2 | zip | Debar | 1 | 135809906 | 20.881 |
| 2 | zip | ClamAV clamscan | 1 | 135809906 | 448.092 |
| 2 | mail | Debar | 1 | 134218107 | 22.974 |
| 2 | mail | ClamAV clamscan | 1 | 134218107 | 1103.006 |
| 3 | zip | ClamAV clamscan | 1 | 135809906 | 474.457 |
| 3 | zip | Debar | 1 | 135809906 | 20.576 |
| 3 | mail | ClamAV clamscan | 1 | 134218107 | 1055.155 |
| 3 | mail | Debar | 1 | 134218107 | 23.139 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 5.744 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamscan | 1 | 136714813 | 18.694 |
| 1 | text | Debar | 5 | 136714813 | 12.107 |
| 1 | html | ClamAV clamscan | 1 | 134606187 | 29.136 |
| 1 | html | Debar | 3 | 134606187 | 14.542 |
| 1 | pdf | ClamAV clamscan | 1 | 135291123 | 136.079 |
| 1 | pdf | Debar | 2 | 135291123 | 13.420 |
| 1 | ole2 | ClamAV clamscan | 1 | 134239741 | 52.546 |
| 1 | ole2 | Debar | 5 | 134239741 | 10.334 |
| 1 | gzip | ClamAV clamscan | 1 | 134734357 | 78.012 |
| 1 | gzip | Debar | 2 | 134734357 | 14.696 |
| 1 | ooxml | ClamAV clamscan | 1 | 134306773 | 153.903 |
| 1 | ooxml | Debar | 2 | 134306773 | 12.504 |
| 1 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 293.629 |
| 1 | tar-gzip | Debar | 1 | 134639571 | 18.883 |
| 1 | tar | ClamAV clamscan | 1 | 137692672 | 96.657 |
| 1 | tar | Debar | 3 | 137692672 | 14.675 |
| 1 | system | ClamAV clamscan | 1 | 134267211 | 42.773 |
| 1 | system | Debar | 4 | 134267211 | 11.210 |
| 2 | text | Debar | 5 | 136714813 | 12.197 |
| 2 | text | ClamAV clamscan | 1 | 136714813 | 18.828 |
| 2 | html | Debar | 3 | 134606187 | 14.613 |
| 2 | html | ClamAV clamscan | 1 | 134606187 | 29.836 |
| 2 | pdf | Debar | 2 | 135291123 | 13.630 |
| 2 | pdf | ClamAV clamscan | 1 | 135291123 | 137.444 |
| 2 | ole2 | Debar | 5 | 134239741 | 10.259 |
| 2 | ole2 | ClamAV clamscan | 1 | 134239741 | 52.742 |
| 2 | gzip | Debar | 2 | 134734357 | 14.923 |
| 2 | gzip | ClamAV clamscan | 1 | 134734357 | 78.227 |
| 2 | ooxml | Debar | 2 | 134306773 | 12.277 |
| 2 | ooxml | ClamAV clamscan | 1 | 134306773 | 154.975 |
| 2 | tar-gzip | Debar | 1 | 134639571 | 19.188 |
| 2 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 302.138 |
| 2 | tar | Debar | 3 | 137692672 | 14.523 |
| 2 | tar | ClamAV clamscan | 1 | 137692672 | 97.499 |
| 2 | system | Debar | 4 | 134267211 | 11.184 |
| 2 | system | ClamAV clamscan | 1 | 134267211 | 42.209 |
| 3 | text | ClamAV clamscan | 1 | 136714813 | 18.884 |
| 3 | text | Debar | 5 | 136714813 | 12.264 |
| 3 | html | ClamAV clamscan | 1 | 134606187 | 31.339 |
| 3 | html | Debar | 3 | 134606187 | 14.638 |
| 3 | pdf | ClamAV clamscan | 1 | 135291123 | 138.141 |
| 3 | pdf | Debar | 2 | 135291123 | 13.656 |
| 3 | ole2 | ClamAV clamscan | 1 | 134239741 | 52.416 |
| 3 | ole2 | Debar | 5 | 134239741 | 10.320 |
| 3 | gzip | ClamAV clamscan | 1 | 134734357 | 77.453 |
| 3 | gzip | Debar | 2 | 134734357 | 14.840 |
| 3 | ooxml | ClamAV clamscan | 1 | 134306773 | 154.868 |
| 3 | ooxml | Debar | 2 | 134306773 | 12.519 |
| 3 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 289.506 |
| 3 | tar-gzip | Debar | 1 | 134639571 | 18.861 |
| 3 | tar | ClamAV clamscan | 1 | 137692672 | 96.433 |
| 3 | tar | Debar | 3 | 137692672 | 14.639 |
| 3 | system | ClamAV clamscan | 1 | 134267211 | 40.484 |
| 3 | system | Debar | 4 | 134267211 | 11.125 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.002 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamd | 1 | 134630997 | 240.854 |
| 1 | bzip2 | Debar | 1 | 134630997 | 20.989 |
| 2 | bzip2 | Debar | 1 | 134630997 | 21.010 |
| 2 | bzip2 | ClamAV clamd | 1 | 134630997 | 245.780 |
| 3 | bzip2 | ClamAV clamd | 1 | 134630997 | 244.506 |
| 3 | bzip2 | Debar | 1 | 134630997 | 21.175 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamd | 1 | 135809906 | 167.727 |
| 1 | zip | Debar | 2 | 135809906 | 12.291 |
| 1 | mail | ClamAV clamd | 1 | 134218107 | 384.098 |
| 1 | mail | Debar | 2 | 134218107 | 13.397 |
| 2 | zip | Debar | 2 | 135809906 | 12.610 |
| 2 | zip | ClamAV clamd | 1 | 135809906 | 167.652 |
| 2 | mail | Debar | 2 | 134218107 | 13.345 |
| 2 | mail | ClamAV clamd | 1 | 134218107 | 367.361 |
| 3 | zip | ClamAV clamd | 1 | 135809906 | 161.514 |
| 3 | zip | Debar | 2 | 135809906 | 12.297 |
| 3 | mail | ClamAV clamd | 1 | 134218107 | 377.272 |
| 3 | mail | Debar | 2 | 134218107 | 12.933 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.003 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamd | 3 | 136714813 | 13.083 |
| 1 | text | Debar | 17 | 136714813 | 10.380 |
| 1 | html | ClamAV clamd | 2 | 134606187 | 16.485 |
| 1 | html | Debar | 9 | 134606187 | 11.026 |
| 1 | pdf | ClamAV clamd | 1 | 135291123 | 45.965 |
| 1 | pdf | Debar | 6 | 135291123 | 10.329 |
| 1 | ole2 | ClamAV clamd | 1 | 134239741 | 16.340 |
| 1 | ole2 | Debar | 20 | 134239741 | 10.334 |
| 1 | gzip | ClamAV clamd | 1 | 134734357 | 51.767 |
| 1 | gzip | Debar | 5 | 134734357 | 10.755 |
| 1 | ooxml | ClamAV clamd | 1 | 134306773 | 50.528 |
| 1 | ooxml | Debar | 7 | 134306773 | 10.744 |
| 1 | tar-gzip | ClamAV clamd | 1 | 134639571 | 100.253 |
| 1 | tar-gzip | Debar | 2 | 134639571 | 10.750 |
| 1 | tar | ClamAV clamd | 1 | 137692672 | 31.676 |
| 1 | tar | Debar | 9 | 137692672 | 11.020 |
| 1 | system | ClamAV clamd | 1 | 134267211 | 11.489 |
| 1 | system | Debar | 15 | 134267211 | 10.471 |
| 2 | text | Debar | 17 | 136714813 | 10.305 |
| 2 | text | ClamAV clamd | 3 | 136714813 | 13.135 |
| 2 | html | Debar | 9 | 134606187 | 10.992 |
| 2 | html | ClamAV clamd | 2 | 134606187 | 16.283 |
| 2 | pdf | Debar | 6 | 135291123 | 10.297 |
| 2 | pdf | ClamAV clamd | 1 | 135291123 | 45.517 |
| 2 | ole2 | Debar | 20 | 134239741 | 10.293 |
| 2 | ole2 | ClamAV clamd | 1 | 134239741 | 15.923 |
| 2 | gzip | Debar | 5 | 134734357 | 10.777 |
| 2 | gzip | ClamAV clamd | 1 | 134734357 | 51.625 |
| 2 | ooxml | Debar | 7 | 134306773 | 10.746 |
| 2 | ooxml | ClamAV clamd | 1 | 134306773 | 51.337 |
| 2 | tar-gzip | Debar | 2 | 134639571 | 10.747 |
| 2 | tar-gzip | ClamAV clamd | 1 | 134639571 | 101.397 |
| 2 | tar | Debar | 9 | 137692672 | 11.102 |
| 2 | tar | ClamAV clamd | 1 | 137692672 | 32.122 |
| 2 | system | Debar | 15 | 134267211 | 10.505 |
| 2 | system | ClamAV clamd | 1 | 134267211 | 11.673 |
| 3 | text | ClamAV clamd | 3 | 136714813 | 12.984 |
| 3 | text | Debar | 17 | 136714813 | 10.379 |
| 3 | html | ClamAV clamd | 2 | 134606187 | 16.303 |
| 3 | html | Debar | 9 | 134606187 | 11.047 |
| 3 | pdf | ClamAV clamd | 1 | 135291123 | 45.789 |
| 3 | pdf | Debar | 6 | 135291123 | 10.323 |
| 3 | ole2 | ClamAV clamd | 1 | 134239741 | 16.170 |
| 3 | ole2 | Debar | 20 | 134239741 | 10.347 |
| 3 | gzip | ClamAV clamd | 1 | 134734357 | 51.814 |
| 3 | gzip | Debar | 5 | 134734357 | 10.817 |
| 3 | ooxml | ClamAV clamd | 1 | 134306773 | 50.883 |
| 3 | ooxml | Debar | 7 | 134306773 | 10.883 |
| 3 | tar-gzip | ClamAV clamd | 1 | 134639571 | 101.331 |
| 3 | tar-gzip | Debar | 2 | 134639571 | 10.732 |
| 3 | tar | ClamAV clamd | 1 | 137692672 | 31.670 |
| 3 | tar | Debar | 9 | 137692672 | 11.061 |
| 3 | system | ClamAV clamd | 1 | 134267211 | 11.606 |
| 3 | system | Debar | 15 | 134267211 | 10.474 |

</details>

## Reproduce a comparison

- Race code: [debar-benchmarks](https://github.com/debar-security/debar-benchmarks) at [8f4f47f](https://github.com/debar-security/debar-benchmarks/tree/8f4f47f1c58a1166c80476654c8eab5dbdc79f09)
- Debar: [debar](https://github.com/debar-security/debar) at [c04bc51](https://github.com/debar-security/debar/tree/c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b), built in [`ghcr.io/debar-security/debar-toolchain@sha256:0fb34cb2b3c52959679c78dadef4d3365f70c3fc7e79fc0d037b371ea0129f0e`](https://github.com/orgs/debar-security/packages/container/package/debar-toolchain)
- ClamAV and its databases: [`ghcr.io/debar-security/debar-clamav-observer@sha256:2b03054759acce91266c05c680f1a13af691f31c4f560df46f1861af02b78f52`](https://github.com/orgs/debar-security/packages/container/package/debar-clamav-observer), from [debar-clamav-harness](https://github.com/debar-security/debar-clamav-harness) at [83db69d](https://github.com/debar-security/debar-clamav-harness/tree/83db69df37ac7ff732e1009e39a6bca761fded63), which also holds the positive control
- Corpus: [debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus) release [v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1)
- Results file: [`results/2026-12-07-47857053619.json`](results/2026-12-07-47857053619.json), run [47857053619](https://github.com/debar-security/debar-benchmarks/actions/runs/47857053619)

Locally, with git, Python 3 and Docker (the corpus needs Python 3.12):

```sh
git clone https://github.com/debar-security/debar-benchmarks.git && cd debar-benchmarks
race/reproduce results/2026-12-07-47857053619.json ../reproduce-work
```

A quick check on a subset: `KINDS=text,pdf ROUNDS=1 SCAN_SECONDS=2 THREADS=0 race/reproduce results/2026-12-07-47857053619.json ../reproduce-work`.

On GitHub's runners, from a fork of this repository:

```sh
gh workflow run reproduce.yml -R YOUR_ACCOUNT/debar-benchmarks -f results-file=results/2026-12-07-47857053619.json -f runner=ubuntu-24.04
gh workflow run speed-race.yml -R YOUR_ACCOUNT/debar-benchmarks -f debar-ref=c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b \
  -f harness-ref=83db69df37ac7ff732e1009e39a6bca761fded63 -f corpus=v1 -f publish=false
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
- **ClamAV limited to the formats Debar supports today.** ClamAV runs with the parsers Debar lacks turned off, by its options (`--scan-elf=no`, `--bytecode=no` and the rest, listed with each run) and an engine switch file beside its databases ([`race/parsers-debar-has.cfg`](race/parsers-debar-has.cfg)). Without this, ClamAV would be doing work Debar does not do, and the ratio would mean nothing.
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

- Executables: ELF parsing (`--scan-elf=no`), and every PE step but the header parse and section hashes: unpackers, the import-table hash, Authenticode and icon matching (`PE:0x10` in the switch file, which keeps section hashes alone). With PE scanning on, `--max-embeddedpe=1` is what keeps ClamAV's search for a PE embedded inside another off; Debar does no embedded-PE search, so this is like for like.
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
| [2026-12-07](results/2026-12-07-47857053619.json) | v1 | [c04bc51](https://github.com/debar-security/debar/tree/c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b) | x86_64 | text 5.3× faster, html 5.6× faster, pdf 21× faster, ole2 22× faster, gzip 10× faster, ooxml 24× faster, zip 19× faster, tar-gzip 15× faster, tar 19× faster, bzip2 9.3× faster, mail 43× faster, system 13× faster |
| [2026-12-07](results/2026-12-07-47857053619.json) | v1 | [c04bc51](https://github.com/debar-security/debar/tree/c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b) | aarch64 | text 5.4× faster, html 4.9× faster, pdf 19× faster, ole2 23× faster, gzip 9.7× faster, ooxml 24× faster, zip 22× faster, tar-gzip 15× faster, tar 19× faster, bzip2 12× faster, mail 48× faster, system 13× faster |
| [2026-11-30](results/2026-11-30-46453494128.json) | v1 | [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493) | x86_64 | text 5.1× faster, html 5.3× faster, pdf 18× faster, ole2 21× faster, gzip 9.1× faster, ooxml 22× faster, zip 19× faster, tar-gzip 9.0× faster, tar 17× faster, bzip2 2.5× slower, mail 43× faster, system 12× faster |
| [2026-11-30](results/2026-11-30-46453494128.json) | v1 | [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493) | aarch64 | text 6.3× faster, html 6.4× faster, pdf 24× faster, ole2 28× faster, gzip 12× faster, ooxml 26× faster, zip 21× faster, tar-gzip 11× faster, tar 23× faster, bzip2 2.0× slower, mail 46× faster, system 15× faster |
| [2026-11-30](results/2026-11-30-46351687496.json) | synthetic | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) | x86_64 | text 7.4× faster, html 5.2× faster, pdf 45× faster, ole2 13× faster, tar 31× faster, system 10× faster, binary 7.1× faster |
| [2026-11-30](results/2026-11-30-46351687496.json) | synthetic | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) | aarch64 | text 9.3× faster, html 5.7× faster, pdf 49× faster, ole2 13× faster, tar 35× faster, system 8.7× faster, binary 9.1× faster |
