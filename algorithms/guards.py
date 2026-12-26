"""Cooperative cancellation for the portable 17-vertex verification tools."""

from pathlib import Path

_STOP = Path(__file__).resolve().parents[1] / "STOP"


def ready():
    """Create STOP at the repository root to interrupt a long traversal."""
    if _STOP.exists():
        raise InterruptedError(f"Stop requested by {_STOP.name}")
    return True
