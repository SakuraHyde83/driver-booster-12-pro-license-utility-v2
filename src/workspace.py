# -*- coding: utf-8 -*-
"""Driver Booster 12 Pro License Setup Utility (v2.3.7) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Driver Booster 12 Pro License Setup Utility"
    version: str = "v2.3.7"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
