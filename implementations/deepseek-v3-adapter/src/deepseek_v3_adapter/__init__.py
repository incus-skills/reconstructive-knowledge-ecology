"""Read-only source adapter for DeepSeek v3 conversation export archives."""

from .reader import ArchiveSnapshot, ArchiveValidationError, inspect_archive

__all__ = ["ArchiveSnapshot", "ArchiveValidationError", "inspect_archive"]
