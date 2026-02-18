# Copyright (c) 2026 Gabriel Mahia
# SPDX-License-Identifier: CC-BY-NC-ND-4.0

"""Domain models for Catholic Network Tools."""

from dataclasses import dataclass
from enum import Enum


class ConnectivityTier(str, Enum):
    """Connectivity profile for a parish site."""

    HIGH = "high"
    MODERATE = "moderate"
    LOW = "low"


@dataclass(frozen=True)
class ParishSite:
    """Represents a church operating site."""

    name: str
    location: str
    connectivity_tier: ConnectivityTier
    has_backup_power: bool


@dataclass(frozen=True)
class SyncPlan:
    """Operational sync guidance per site."""

    site_name: str
    sync_window: str
    max_payload_kb: int
    requires_operator_review: bool
    guidance: str
