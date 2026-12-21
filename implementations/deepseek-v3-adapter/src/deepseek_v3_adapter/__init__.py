"""Read-only source adapter for DeepSeek v3 conversation export archives."""

from .reader import (
    ArchiveSnapshot,
    ArchiveValidationError,
    SourceArchive,
    inspect_archive,
    read_archive,
    reconstruct_structure,
)

__all__ = [
    "ArchiveSnapshot",
    "ArchiveValidationError",
    "SourceArchive",
    "inspect_archive",
    "read_archive",
    "reconstruct_structure",
]
