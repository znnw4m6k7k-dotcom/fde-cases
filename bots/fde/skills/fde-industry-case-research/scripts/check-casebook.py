"""Check paired Markdown casebooks produced with the FDE casebook template."""

import argparse
import re
import sys
from pathlib import Path


CASE_ID = re.compile(r"[A-Z][0-9]{2,}")
LINK = re.compile(r"\]\(https?://[^\s)]+\)", re.IGNORECASE)
URL = re.compile(r"https?://|www\.", re.IGNORECASE)


def read_casebook(path, sourced):
    text = path.read_text(encoding="utf-8-sig")
    cases = {}
    ranked = []
    table = None
    for line_number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            table = None
            continue
        cells = tuple(cell.strip() for cell in re.split(r"(?<!\\)\|", stripped[1:-1]))
        if cells[:2] == ("编号", "案例"):
            expected_columns = 5 if sourced else 4
            if len(cells) != expected_columns or (sourced and cells[-1] != "原始来源"):
                raise ValueError(f"{path.name}:{line_number}: unexpected case table header")
            table = "cases"
            continue
        if cells[:2] == ("排名", "案例"):
            table = "ranked" if cells[-1] == "参考编号" else None
            continue
        if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if table == "cases":
            case_id = cells[0]
            if not CASE_ID.fullmatch(case_id) or case_id in cases:
                raise ValueError(f"{path.name}:{line_number}: invalid or duplicate case ID")
            if len(cells) != (5 if sourced else 4) or not all(cells):
                raise ValueError(f"{path.name}:{line_number}: incomplete case row")
            if sourced and not LINK.search(cells[-1]):
                raise ValueError(f"{path.name}:{line_number}: missing original source link")
            cases[case_id] = cells[:4]
        elif table == "ranked":
            if len(cells) != 5 or not cells[0].isdigit() or not all(cells):
                raise ValueError(f"{path.name}:{line_number}: incomplete ranked row")
            ranked.append(cells)
    if not cases:
        raise ValueError(f"{path.name}: no case table entries")
    if not sourced and URL.search(text):
        raise ValueError(f"{path.name}: URL found in anonymized copy")
    ranks = set()
    for rank, _, _, _, references in ranked:
        rank_number = int(rank)
        if rank_number in ranks:
            raise ValueError(f"{path.name}: repeated rank {rank}")
        ranks.add(rank_number)
        ids = re.split(r"[、,，\s]+", references)
        if unknown := set(ids) - cases.keys():
            raise ValueError(f"{path.name}: unknown case ID at rank {rank}: {', '.join(sorted(unknown))}")
    return cases, ranked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sourced", type=Path)
    parser.add_argument("anonymized", type=Path)
    args = parser.parse_args()
    try:
        sourced, sourced_ranked = read_casebook(args.sourced, sourced=True)
        anonymized, anonymized_ranked = read_casebook(args.anonymized, sourced=False)
        if list(sourced.items()) != list(anonymized.items()):
            raise ValueError("Case IDs, order, or source-neutral content differ between copies")
        if sourced_ranked != anonymized_ranked:
            raise ValueError("Ranked opportunities or case references differ between copies")
    except (OSError, UnicodeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Checked {len(sourced)} cases and {len(sourced_ranked)} ranked opportunities in both copies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
