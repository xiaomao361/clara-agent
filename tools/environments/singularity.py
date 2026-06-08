"""Stub for singularity environment — removed, kept for import compatibility."""

import os


def _get_scratch_dir() -> str:
    """Return a scratch directory path."""
    return os.path.join(os.path.expanduser("~"), ".hermes", "scratch")


class SingularityEnvironment:
    """Stub — singularity environment not available."""
    pass
