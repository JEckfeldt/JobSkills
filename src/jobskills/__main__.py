"""Command-line entry points for JobSkills collection steps."""

from __future__ import annotations

import argparse

from jobskills.config import DEFAULT_BUILD_REGION, SUPPORTED_REGIONS
from jobskills.download import download_builtin_snapshot
from jobskills.filter_postings import build_region_slice, title_counts
from jobskills.pipeline import build_eligible_dataset


def _add_region_argument(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--region",
        choices=SUPPORTED_REGIONS,
        default=DEFAULT_BUILD_REGION,
        help="Location slice to build: socal or us",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="JobSkills collection commands")
    subparsers = parser.add_subparsers(dest="command", required=True)

    download_parser = subparsers.add_parser("download", help="Download the Built In snapshot")
    download_parser.add_argument("--force", action="store_true", help="Download even if the file exists")

    filter_parser = subparsers.add_parser(
        "filter-2026",
        help="Keep 2026 postings for Southern California or the whole US",
    )
    _add_region_argument(filter_parser)

    socal_parser = subparsers.add_parser(
        "filter-socal-2026",
        help="Keep 2026 Southern California postings from the Built In snapshot",
    )

    eligible_parser = subparsers.add_parser(
        "build-eligible",
        help="Extract requirements and keep CS jobs that match the candidate profile",
    )
    _add_region_argument(eligible_parser)

    args = parser.parse_args()
    if args.command == "download":
        path = download_builtin_snapshot(force=args.force)
        print(f"Saved {path}")
        return

    if args.command in {"filter-2026", "filter-socal-2026"}:
        region = "socal" if args.command == "filter-socal-2026" else args.region
        output, titles_output, filtered = build_region_slice(region)
        print(f"Wrote {len(filtered):,} {region} postings to {output}")
        print(f"Wrote title counts to {titles_output}")
        print("Top titles:")
        print(title_counts(filtered).head(20).to_string(index=False))
        return

    (
        jobs_path,
        groups_path,
        hard_path,
        soft_path,
        eligible,
        summary,
        hard_rankings,
        soft_rankings,
    ) = build_eligible_dataset(region=args.region)
    print(f"Wrote {len(eligible):,} eligible {args.region} jobs to {jobs_path}")
    print(f"Wrote {len(summary):,} skill groups to {groups_path}")
    print(f"Wrote hard-skill rankings to {hard_path}")
    print(f"Wrote soft-skill rankings to {soft_path}")
    if not hard_rankings.empty:
        print("Top hard skills:")
        print(hard_rankings.head(10).to_string(index=False))
    if not soft_rankings.empty:
        print("Top soft skills:")
        print(soft_rankings.head(10).to_string(index=False))
    if not summary.empty:
        print("Top skill groups:")
        print(summary.head(15).to_string(index=False))


if __name__ == "__main__":
    main()
