"""Set a reproduced architecture's ratios beside the published ones for the same architecture.

  compare.py PUBLISHED_RESULTS.json REPRODUCED_ARCHITECTURE.json
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from render import figures, mib, shards_of, verdict  # noqa: E402


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    published = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    reproduced = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    same = [a for a in published["architectures"] if a["architecture"] == reproduced["architecture"]]
    published_machines = sorted(
        {shard["machine"]["processor"] for architecture in same for shard in shards_of(architecture)}
    )
    print(
        f"Reproduced on {reproduced['machine']['processor']} ({reproduced['architecture']}), published on "
        f"{', '.join(published_machines) if published_machines else 'no machine of this architecture'}."
    )
    for threaded in (False, True):
        mine = figures(reproduced, threaded)
        if not mine:
            continue
        theirs = {row["kind"]: row for row in (figures(same[0], threaded) or [])} if same else {}
        print()
        print("clamd against debar --threads" if threaded else "clamscan against debar, one thread")
        print("| Kind | ClamAV MiB/s | Debar MiB/s | Reproduced ratio | Published ratio |")
        print("| --- | ---: | ---: | ---: | ---: |")
        for row in mine:
            published_ratio = verdict(theirs[row["kind"]]["ratio"]["median"]) if row["kind"] in theirs else "not published"
            print(f"| {row['kind']} | {mib(row['reference']['median'])} | {mib(row['debar']['median'])} "
                  f"| {verdict(row['ratio']['median'])} | {published_ratio} |")


if __name__ == "__main__":
    main()
