"""Command-line entry points for JobSkills collection steps."""

from __future__ import annotations

import argparse

from jobskills.download import download_builtin_snapshot
from jobskills.filter_postings import build_socal_2026_slice, title_counts
from jobskills.pipeline import build_eligible_dataset


def main() -> None:
    parser = argparse.ArgumentParser(description="JobSkills collection commands")
    subparsers = parser.add_subparsers(dest="command", required=True)

    download_parser = subparsers.add_parser("download", help="Download the Built In snapshot")
    download_parser.add_argument("--force", action="store_true", help="Download even if the file exists")

    subparsers.add_parser(
        "filter-socal-2026",
        help="Keep 2026 Southern California postings from the Built In snapshot",
    )
    subparsers.add_parser(
        "build-eligible",
        help="Extract requirements and keep CS jobs that match the candidate profile",
    )

    args = parser.parse_args()
    if args.command == "download":
        path = download_builtin_snapshot(force=args.force)
        print(f"Saved {path}")
        return

    if args.command == "filter-socal-2026":
        output, titles_output, filtered = build_socal_2026_slice()
        print(f"Wrote {len(filtered):,} postings to {output}")
        print(f"Wrote title counts to {titles_output}")
        print("Top titles:")
        print(title_counts(filtered).head(20).to_string(index=False))
        return

    jobs_path, groups_path, eligible, summary = build_eligible_dataset()
    print(f"Wrote {len(eligible):,} eligible jobs to {jobs_path}")
    print(f"Wrote {len(summary):,} skill groups to {groups_path}")
    if not summary.empty:
        print("Top skill groups:")
        print(summary.head(15).to_string(index=False))


if __name__ == "__main__":
    main()
