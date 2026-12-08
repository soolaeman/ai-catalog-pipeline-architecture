# AI Catalog Pipeline Architecture (Sanitized Blueprint)

> **Sanitized architectural showcase** of a production AI-assisted inventory pipeline that converts unstructured daily supplier messages into a clean, deduplicated, SEO-ready e-commerce catalog—with zero manual data entry.

## Business Problem

In fragmented B2B/B2C resale markets, suppliers post available inventory in chat groups using inconsistent text formats, mixed units, and unwatermarked photos. Managing thousands of listings manually via spreadsheets and copy-pasting causes:
- Slow updates and stale "sold" items still showing on the website
- Broken spreadsheet formulas and duplicate SKUs when suppliers repost old items
- High image hosting costs and inconsistent product categorization

## Solution Architecture

```mermaid
flowchart LR
    A["Supplier Channels (Unstructured Posts)"] --> B["Scheduled Ingestion (GitHub Actions)"]
    B --> C["AI Vision & Text Normalizer (58 Categories)"]
    C --> D["Image Pipeline (Compress, WebP, Watermark, Fingerprint)"]
    D --> E["Object Storage (Cloudflare R2)"]
    C --> F["Catalog Master (SQLite / Cloudflare D1)"]
    F --> G["Headless Storefront (Next.js)"]
    F --> H["SOLD Radar & Repost Guard"]
    H --> F
```

## Key Engineering & Operational Patterns

1. **Scheduled Zero-Click Ingestion:** Replaced manual local `.bat` scripts and spreadsheets with scheduled GitHub Actions jobs.
2. **AI Vision Classification & Batch Repair:** Automatically classifies messy posts into structured categories, extracts dimensions/specs, and normalizes pricing formats (preventing thousand-separator misreads).
3. **Duplicate & Repost Guard:** Uses image fingerprinting + repost verification queues so re-posted items are flagged instead of creating duplicate SKUs or false `SOLD` triggers.
4. **Real-Time `SOLD` Sync Without Redeploys:** Live availability overrides stored in Cloudflare D1 immediately reflect on the storefront without triggering full static rebuilds.
5. **URL Redirect Protection:** Preserves legacy URLs (`3,600+` redirects) and `1,600+` sold records during syncs so organic search rankings are never lost.

## Verified Production Outcomes

- **Catalog Scale:** `3,000+` structured product pages & `5,000+` optimized photos
- **Search Visibility:** `40K+` Google impressions (avg. position `9.7`)
- **Lead Generation:** `~750` organic WhatsApp leads/year with `$0` ad spend
- **Read Latency:** Sub-10ms catalog reads after migrating off paid hosted DB tiers

## Repository Contents

- [`examples/dedup_and_normalize.py`](examples/dedup_and_normalize.py) — Runnable Python price-normalizer (handles `2,5jt`, `750k`, thousand separators) & perceptual-hash repost detector
- [`.github/workflows/catalog-sync.example.yml`](.github/workflows/catalog-sync.example.yml) — Sanitized scheduled GitHub Actions pipeline template
- [`schema/catalog_sample.sql`](schema/catalog_sample.sql) — Sanitized relational schema for catalog items, image fingerprints, and real-time status overrides
- [`architecture/pipeline-spec.yaml`](architecture/pipeline-spec.yaml) — Declarative pipeline stage specification & guardrails

---

*Note: All supplier names, credentials, pricing formulas, and production data have been removed from this public showcase.*
