# Copyright (c) 2026 Gabriel Mahia
# SPDX-License-Identifier: CC-BY-NC-ND-4.0

"""CLI for generating Catholic Network Tools sync plans."""

from argparse import ArgumentParser

from .models import ConnectivityTier, ParishSite
from .planner import build_sync_plan


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Generate parish sync plan")
    parser.add_argument("--name", required=True)
    parser.add_argument("--location", required=True)
    parser.add_argument("--tier", choices=[tier.value for tier in ConnectivityTier], required=True)
    parser.add_argument("--backup-power", action="store_true")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    site = ParishSite(
        name=args.name,
        location=args.location,
        connectivity_tier=ConnectivityTier(args.tier),
        has_backup_power=args.backup_power,
    )
    plan = build_sync_plan(site)
    print(f"site={plan.site_name}")
    print(f"sync_window={plan.sync_window}")
    print(f"max_payload_kb={plan.max_payload_kb}")
    print(f"requires_operator_review={plan.requires_operator_review}")
    print(f"guidance={plan.guidance}")


if __name__ == "__main__":
    main()
