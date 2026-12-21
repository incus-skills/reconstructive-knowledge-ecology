"""Read-only source adapter and portable importer for DeepSeek v3 archives."""

from .reader import (
    ArchiveSnapshot,
    ArchiveValidationError,
    SourceArchive,
    inspect_archive,
    read_archive,
    read_member_bytes,
    reconstruct_structure,
)
from .bundle import BundleConflictError, BundleError, BundleResult, import_bundle

__all__ = [
    "ArchiveSnapshot",
    "ArchiveValidationError",
    "BundleConflictError",
    "BundleError",
    "BundleResult",
    "SourceArchive",
    "import_bundle",
    "inspect_archive",
    "read_archive",
    "read_member_bytes",
    "reconstruct_structure",
]
