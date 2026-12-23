"""Command-line entry points for JobSkills collection steps."""

from __future__ import annotations

import argparse

from jobskills.config import DEFAULT_BUILD_REGION, SUPPORTED_REGIONS
from jobskills.download import download_builtin_snapshot
from jobskills.filter_postings import build_region_slice, title_counts
from jobskills.pipeline import build_eligible_dataset
from jobskills.sql_rankings import SqlRankingResult, build_sql_rankings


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

    subparsers.add_parser(
        "filter-socal-2026",
        help="Alias for `filter-2026 --region socal`",
    )

    eligible_parser = subparsers.add_parser(
        "build-eligible",
        help="Extract requirements and keep CS jobs that match the candidate profile",
    )
    _add_region_argument(eligible_parser)

    sql_parser = subparsers.add_parser(
        "rank-sql",
        help="Load eligible jobs into SQLite and write SQL skill rankings",
    )
    _add_region_argument(sql_parser)

    serve_parser = subparsers.add_parser(
        "serve",
        help="Run the local read-only rankings API",
    )
    serve_parser.add_argument("--host", default="127.0.0.1", help="Host to bind")
    serve_parser.add_argument("--port", type=int, default=8000, help="Port to bind")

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

    if args.command == "rank-sql":
        sql_result = build_sql_rankings(region=args.region)
        _print_sql_rankings(args.region, sql_result)
        return

    if args.command == "serve":
        import uvicorn

        uvicorn.run("jobskills.api:app", host=args.host, port=args.port, reload=False)
        return

    result = build_eligible_dataset(region=args.region)
    print(f"Wrote {len(result.eligible):,} eligible {args.region} jobs to {result.jobs_path}")
    print(f"Wrote {len(result.summary):,} skill groups to {result.groups_path}")
    print(f"Wrote hard-skill rankings to {result.hard_rankings_path}")
    print(f"Wrote soft-skill rankings to {result.soft_rankings_path}")
    _print_sql_rankings(args.region, result.sql_rankings)
    if not result.hard_rankings.empty:
        print("Top hard skills:")
        print(result.hard_rankings.head(10).to_string(index=False))
    if not result.soft_rankings.empty:
        print("Top soft skills:")
        print(result.soft_rankings.head(10).to_string(index=False))
    if not result.summary.empty:
        print("Top skill groups:")
        print(result.summary.head(15).to_string(index=False))


def _print_sql_rankings(region: str, sql_result: SqlRankingResult) -> None:
    print(f"Wrote {region} SQLite database to {sql_result.db_path}")
    print(f"Wrote SQL hard-skill rankings to {sql_result.hard_rankings_path}")
    print(f"Wrote SQL tool rankings to {sql_result.tool_rankings_path}")
    print(f"Wrote SQL soft-skill rankings to {sql_result.soft_rankings_path}")
    if not sql_result.hard_rankings.empty:
        print("Top SQL hard skills:")
        print(sql_result.hard_rankings.head(10).to_string(index=False))
    if not sql_result.tool_rankings.empty:
        print("Top SQL tools:")
        print(sql_result.tool_rankings.head(10).to_string(index=False))
    if not sql_result.soft_rankings.empty:
        print("Top SQL soft skills:")
        print(sql_result.soft_rankings.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
