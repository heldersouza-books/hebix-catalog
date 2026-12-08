# HEBIX IPTV Catalog

Structured JSON catalog extracted from the HEBIX IPTV M3U playlist for use with the HEBIX Roku application.

## Structure

```
hebix-catalog/
├── catalog/
│   ├── live.json       # Live TV channels (58,923 entries)
│   ├── movies.json     # Movies/VOD content (243,266 entries)
│   ├── series.json     # TV Series (1,211 entries)
│   ├── episodes.json   # Episodes (0 entries - not in M3U)
│   └── categories.json # Category index with counts
├── metadata/
│   ├── epg.json               # EPG metadata (placeholder)
│   ├── catalog-info.json      # Generation metadata and statistics
│   ├── validation-report.json # Validation results
│   ├── unknown.json           # Unclassified entries (0)
│   ├── promo.json             # Promotional entries (1)
│   └── adult.json             # Adult content (12,134 entries)
├── scripts/
│   └── build_catalog.py       # Reproducible build script
├── config/
│   └── version.json           # Catalog version info
├── .gitignore
└── README.md
```

## Record Format

Each catalog entry follows this structure:

```json
{
  "id": "unique_identifier",
  "type": "live|movie|series|episode|promo|adult",
  "name": "Display Name",
  "category": "Category Name",
  "logo": "https://example.com/logo.png",
  "tvg_id": "original_tvg_id",
  "tvg_name": "original_tvg_name"
}
```

**Security Notes:**
- No stream URLs are included
- No credentials or authentication tokens
- Logo URLs validated for sensitive parameters
- Original M3U file excluded from repository

## API Compatibility

This catalog maintains compatibility with the HEBIX PHP API endpoints:

- `?a=cats&k=0` - Live categories → `catalog/categories.json` (filtered by type)
- `?a=cats&k=1` - Movie categories → `catalog/categories.json` (filtered by type)
- `?a=cats&k=2` - Series categories → `catalog/categories.json` (filtered by type)
- `?a=list&kind=0` - Live list → `catalog/live.json`
- `?a=list&kind=1` - Movie list → `catalog/movies.json`
- `?a=list&kind=2` - Series list → `catalog/series.json`
- `?a=item&kind=X&id=Y` - Item details → Look up ID in appropriate catalog
- `?a=show&id=Y` - Series with episodes → `catalog/series.json` + episode data
- `?a=epg&id=Y` - EPG data → Requires separate XMLTV source (not in M3U)

## Generation

```bash
cd hebix-catalog
python3 scripts/build_catalog.py
```

Requires Python 3.8+. Source M3U must be at `~/Downloads/hebix_lista.m3u` or update `M3U_PATH` in script.

## Statistics (Latest Build)

| Type | Count |
|------|-------|
| Live Channels | 58,923 |
| Movies | 243,266 |
| Series | 1,211 |
| Adult | 12,134 |
| Promo | 1 |
| **Total** | **315,535** |
| Categories | 101 |
| Duplicates Removed | 3,952 |

## Roku Integration

The HEBIX Roku app (v2.5.1+) consumes this catalog via an intermediate authenticated service:

1. Roku app requests catalog from intermediate service (HTTPS)
2. Service authenticates with GitHub (PAT/OAuth stored server-side only)
3. Service returns JSON catalog to Roku
4. Roku uses IDs to request stream URLs from PHP API (`?a=item&kind=X&id=Y`)
5. PHP API returns authenticated stream URL
6. Roku player plays content

**Never embed GitHub tokens in the Roku application.**

## License

Private repository - for authorized HEBIX deployment only.