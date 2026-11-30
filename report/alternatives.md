## Market alternatives

A speed ratio is only honest between scanners that run the same signatures and must find the same detections: otherwise the faster scanner may simply be doing less work, or different work. Nothing below is claimed without a measurement in this repository.

| Scanner | Raced here | Why |
| --- | --- | --- |
| ClamAV `clamscan` | Yes, one thread | Debar reads ClamAV's signature databases unchanged, so both do the same work and the race proves they find the same detections. |
| ClamAV `clamd` | Yes, at equal threads, where a run has a threaded section | The same engine as `clamscan`, kept loaded, scanning many files at once: how most servers run ClamAV. Raced against `debar measure-scan --threads N` at the same thread count. |
| YARA, YARA-X | No | They run YARA rules, not ClamAV databases. A rule set and a ClamAV database look for different things in different ways, so a ratio would compare the rules, not the scanners. |
| Commercial engines (for example Microsoft Defender, Sophos, ESET, Kaspersky, Bitdefender) | No | Their signatures are their own and not published, so neither the work done nor the detections can be made equal; their licences may also restrict publishing benchmarks. |
