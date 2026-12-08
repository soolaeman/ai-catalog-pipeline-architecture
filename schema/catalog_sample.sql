-- Sanitized Catalog & Real-Time Status Schema (SQLite / Cloudflare D1)
-- Demonstrates separation between master catalog records, image fingerprints,
-- and real-time availability overrides without requiring full storefront redeploys.

CREATE TABLE IF NOT EXISTS catalog_items (
    sku TEXT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    category_slug TEXT NOT NULL,
    condition_grade TEXT DEFAULT 'used',
    dim_length_cm INTEGER,
    dim_width_cm INTEGER,
    dim_height_cm INTEGER,
    public_status TEXT NOT NULL DEFAULT 'READY', -- READY | SOLD | ARCHIVED
    source_channel_hash TEXT,                    -- anonymized supplier channel reference
    image_count INTEGER DEFAULT 0,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS image_fingerprints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT NOT NULL,
    r2_object_key TEXT NOT NULL,
    perceptual_hash TEXT NOT NULL,
    width_px INTEGER,
    height_px INTEGER,
    created_at TEXT NOT NULL,
    FOREIGN KEY (sku) REFERENCES catalog_items(sku)
);

CREATE TABLE IF NOT EXISTS unit_status_overrides (
    sku TEXT PRIMARY KEY,
    override_status TEXT NOT NULL,               -- SOLD | READY | HOLD
    reason TEXT,
    updated_by_role TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS url_redirects (
    old_path TEXT PRIMARY KEY,
    new_path TEXT NOT NULL,
    http_status INTEGER NOT NULL DEFAULT 301,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_catalog_status ON catalog_items(public_status, category_slug);
CREATE INDEX IF NOT EXISTS idx_fingerprints_phash ON image_fingerprints(perceptual_hash);
