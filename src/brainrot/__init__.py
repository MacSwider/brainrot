"""
brainrot - A functional anti-library for when you want to make other programmers
question their life choices, but still need your code to work.

Warning: This library is intentionally absurd. Use at your own risk (and sanity).
"""

from .core import casino, maybe
from .types import (
    AntiFloat,
    LazyString,
    GhostValue,
    Pointer,
    SchrödingerVar,
)
from .importer import preimport, EncryptedModuleImporter
from .seppuku import Seppuku, SeppukuList, SeppukuError
from .gaslight import Gaslight
from ._version import __version__

# Gaslight activates automatically when imported
from . import gaslight  # noqa: F401

__all__ = [
    # Core functions
    "casino",
    "maybe",
    # Types
    "AntiFloat",
    "LazyString",
    "GhostValue",
    "Pointer",
    "SchrödingerVar",
    # Seppuku
    "Seppuku",
    "SeppukuList",
    "SeppukuError",
    # Import utilities
    "preimport",
    "EncryptedModuleImporter",
    # Gaslight
    "Gaslight",
]
