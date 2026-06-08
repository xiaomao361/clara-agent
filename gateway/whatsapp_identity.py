"""Stub for whatsapp_identity — whatsapp platform removed, kept for import compatibility."""

import re


def canonical_whatsapp_identifier(identifier: str) -> str:
    """Return a canonical WhatsApp-style identifier (digits only)."""
    if not identifier:
        return ""
    return re.sub(r"[^\d]", "", identifier)


def normalize_whatsapp_identifier(identifier: str) -> str:
    """Normalize a WhatsApp identifier — strip non-digits."""
    return canonical_whatsapp_identifier(identifier)


def expand_whatsapp_aliases(identifier: str) -> str:
    """Stub — no alias expansion without whatsapp platform."""
    return identifier or ""
