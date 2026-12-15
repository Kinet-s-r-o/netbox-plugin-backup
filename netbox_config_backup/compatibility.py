"""Which NetBox versions this plugin release was actually tested on.

``PluginConfig.max_version`` is a hard stop that disables the plugin (and, for a bad
import, NetBox itself). It is therefore kept wide, and this module provides the
softer signal: a warning, shown in the log and on the Overview page, whenever NetBox
is newer than the series the release was verified against.
"""

from __future__ import annotations

import re

# Newest NetBox (major, minor) series the full test and smoke procedure was run on.
# Raise it only after the procedure in COMPATIBILITY.md has passed on the new series.
TESTED_SERIES = (4, 6)

_SERIES = re.compile(r"\s*v?(\d+)\.(\d+)")


def parse_series(version: str) -> tuple[int, int] | None:
    match = _SERIES.match(version or "")
    return (int(match.group(1)), int(match.group(2))) if match else None


def untested_netbox_version(version: str) -> str:
    """Return ``version`` when it is newer than the tested series, otherwise ``""``."""

    series = parse_series(version)
    if series is None or series <= TESTED_SERIES:
        return ""
    return version.strip()


def current_netbox_version() -> str:
    from django.conf import settings

    release = getattr(settings, "RELEASE", None)
    return str(getattr(release, "version", "") or getattr(settings, "VERSION", "") or "")
