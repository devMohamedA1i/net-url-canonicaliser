"""RFC 3986 URL canonicalisation."""

from .core import canonical_key, canonicalise, equivalent, remove_dot_segments

__version__ = "0.1.0"
__all__ = ["canonical_key", "canonicalise", "equivalent", "remove_dot_segments"]
