# Copyright (c) 2026 Gabriel Mahia
# SPDX-License-Identifier: CC-BY-NC-ND-4.0

"""Planner logic for resilient parish data synchronization."""

import logging

from .models import ConnectivityTier, ParishSite, SyncPlan

LOGGER = logging.getLogger(__name__)


def build_sync_plan(site: ParishSite) -> SyncPlan:
    """Build a site-specific sync plan for mixed-connectivity environments."""
    LOGGER.info(
        "Building sync plan",
        extra={"site": site.name, "tier": site.connectivity_tier.value},
    )

    if site.connectivity_tier == ConnectivityTier.HIGH:
        return SyncPlan(
            site_name=site.name,
            sync_window="every_15_minutes",
            max_payload_kb=1_024,
            requires_operator_review=False,
            guidance=(
                "Enable near-real-time updates for sacramental records and finance summaries. "
                "Suitable for well-connected parishes such as urban campuses in Westlands."
            ),
        )

    if site.connectivity_tier == ConnectivityTier.MODERATE:
        return SyncPlan(
            site_name=site.name,
            sync_window="hourly",
            max_payload_kb=512,
            requires_operator_review=False,
            guidance=(
                "Prefer batched updates and retry queues. Avoid peak-hour transfers where possible."
            ),
        )

    requires_review = not site.has_backup_power
    return SyncPlan(
        site_name=site.name,
        sync_window="nightly",
        max_payload_kb=128,
        requires_operator_review=requires_review,
        guidance=(
            "Use offline-first capture and nightly sync with compressed payloads. "
            "For remote missions such as Maralal, keep a printable daily operations fallback."
        ),
    )
