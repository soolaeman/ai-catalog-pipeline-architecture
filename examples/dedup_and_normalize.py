"""
Price Normalizer & Image Deduplication Starter
----------------------------------------------
Prevents two common bugs in automated resale/marketplace catalog pipelines:
1. Thousand-separator misreads (e.g., "1.500.000" vs "1,5jt" vs "1500k")
2. Duplicate SKUs created when suppliers repost the same photo weeks later.
"""

from __future__ import annotations

import hashlib
import re
from typing import Iterable


def normalize_idr_price(raw: str) -> int | None:
    """Parse messy Indonesian/SEA supplier price strings into integer IDR."""
    s = raw.strip().lower().replace("rp", "").replace("idr", "").strip()
    if not s:
        return None

    # Handle shorthand like "2,5jt", "1.8 juta", "750rb", "750k"
    m_jt = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:jt|juta)\b", s)
    if m_jt:
        val = float(m_jt.group(1).replace(",", "."))
        return int(round(val * 1_000_000))

    m_rb = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:rb|ribu|k)\b", s)
    if m_rb:
        val = float(m_rb.group(1).replace(",", "."))
        return int(round(val * 1_000))

    # Strip thousand separators (dots or commas followed by 3 digits)
    cleaned = re.sub(r"[.,](?=\d{3}\b)", "", s)
    digits = re.search(r"\b(\d{4,10})\b", cleaned)
    return int(digits.group(1)) if digits else None


def content_fingerprint(image_bytes: bytes) -> str:
    """Fast SHA-256 fingerprint for exact duplicate detection (pair with pHash for resized reposts)."""
    return hashlib.sha256(image_bytes).hexdigest()[:16]


def hamming_distance(hex_a: str, hex_b: str) -> int:
    """Compare two perceptual hex hashes; distance <= 8 usually indicates a reposted image."""
    return bin(int(hex_a, 16) ^ int(hex_b, 16)).count("1")


def find_repost_candidates(new_phash: str, existing: Iterable[tuple[str, str]], threshold: int = 8) -> list[str]:
    """Return existing SKUs whose perceptual hash is within threshold distance."""
    return [sku for sku, phash in existing if hamming_distance(new_phash, phash) <= threshold]


if __name__ == "__main__":
    samples = ["Rp 2.500.000", "2,5jt nego", "750k", "1.85 juta", "Rp12.000.000"]
    for sample in samples:
        print(f"{sample:16s} -> {normalize_idr_price(sample)}")
