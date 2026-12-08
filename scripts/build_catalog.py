#!/usr/bin/env python3
"""
HEBIX IPTV Catalog Builder
Parses M3U playlist and generates structured JSON catalog files.
"""

import re
import json
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict
from urllib.parse import urlparse, parse_qs

M3U_PATH = Path("/var/home/helder/Downloads/hebix_lista.m3u")
OUTPUT_DIR = Path("/var/home/helder/hebix-catalog")

CATALOG_DIR = OUTPUT_DIR / "catalog"
METADATA_DIR = OUTPUT_DIR / "metadata"

CATALOG_DIR.mkdir(parents=True, exist_ok=True)
METADATA_DIR.mkdir(parents=True, exist_ok=True)

LIVE_CATEGORIES = {
    "REDE RECORD", "REDE BANDEIRANTES", "GLOBO | CAPITAIS", "GLOBO | REGIONAIS",
    "SBT", "NOTICIAS", "ESPORTES", "PREMIERE", "SPORTV",
    "ESPN", "HISTORY", "DISCOVERY", "HBO", "TELECINE", "CINE SKY",
    "CANAIS 24H", "CANAIS | FHD H265", "CANAIS | UHD 4K", "ABERTOS",
    "VARIEDADES", "INFANTIL", "RELIGIOSOS", "DOCUMENTÁRIOS",
    "PPV |", "UFC", "NFL", "NBA", "DAZN", "ONE FOOTBAL", "NSPORTS",
    "SPORTYNET", "CAZÉTV", "GOAT", "APPLE TV", "AMAZON PRIME",
    "PARAMOUNT+", "MAX", "DISNEY+", "SKY", "CINE SKY",
    "UHD| 4K", "EVENTOS EM DESTAQUE", "A FAZENDA 2026"
}

VOD_CATEGORIES = {
    "FILMES E SÉRIES", "NETFLIX", "PRIME VIDEO", "GLOBOPLAY", "HBO MAX",
    "DISNEY+", "PARAMOUNT+", "DISCOVERY+", "CRUNCHYROLL", "APPLE TV+",
    "STAR+", "FUNIMATION NOW", "SBT+", "CLARO VIDEO", "PLUTOTV",
    "LIONSGATE", "AMC PLUS", "BRASIL PARALELO", "UNIVER", "DIRECTV",
    "TOP LANÇAMENTOS", "NOVELAS", "LEGENDADAS", "LEGENDADOS", "OUTRAS PRODUTORAS",
    "DORAMAS LEGENDADOS", "NOVELAS TURCAS", "DORAMAS", "NACIONAIS",
    "TOP LANÇAMENTOS 2026", "TOP LANÇAMENTOS", "PROGRAMAS DE TV", "ESPECIAL DE NATAL",
    "REELSSHORTS", "SHOWS", "DUBLAGEM NAO OFICIAL", "CINEMA",
    "FILMES | FICCAO", "FILMES | DRAMA"
}

GENRE_CATEGORIES = {
    "AÇÃO", "COMEDIA", "DRAMA", "TERROR", "SUSPENSE", "FICCAO CIENTIFICA",
    "FANTASIA", "CRIME", "ROMANCE", "AVENTURA", "GUERRA", "FAROESTE",
    "ANIMACAO", "DOCUMENTÁRIO", "FAMILIA", "STAND UP COMEDY", "ESPECIAL INFANTIL"
}

SERIES_INDICATORS = {
    "SÉRIES", "SERIES", "TEMPORADA", "EPISÓDIO", "EPISODIO",
    "SEASON", "EPISODE", "CAPÍTULO", "CAPITULO"
}

ADULT_CATEGORIES = {
    "ADULTOS", "+18", "ONLYFANS", "BELLA DA SEMANA"
}

PROMO_CATEGORIES = {
    "APOIE", "SORTEIO"
}


def clean_category(cat: str) -> str:
    cat = cat.strip()
    cat = re.sub(r'^[\s\W_]+', '', cat)
    cat = re.sub(r'[\s\W_]+$', '', cat)
    cat = re.sub(r'\s+', ' ', cat)
    return cat


def normalize_cat(cat: str) -> str:
    cat = re.sub(r'\s+', ' ', cat.strip().lower())
    cat = re.sub(r'[\s\W_]+$', '', cat)
    return cat


def classify_entry(name: str, category: str, tvg_id: str) -> tuple[str, str]:
    cat_clean = clean_category(category)
    cat_normalized = normalize_cat(cat_clean)
    name_lower = name.lower()

    for promo in PROMO_CATEGORIES:
        if promo.lower() in cat_normalized:
            return "promo", "promo"

    for adult in ADULT_CATEGORIES:
        if adult.lower() in cat_normalized:
            return "adult", "adult"

    is_live_category = False
    matched_live = []
    for live_cat in LIVE_CATEGORIES:
        if normalize_cat(live_cat) in cat_normalized:
            is_live_category = True
            matched_live.append(live_cat)

    is_vod_category = False
    matched_vod = []
    for vod_cat in VOD_CATEGORIES:
        if normalize_cat(vod_cat) in cat_normalized:
            is_vod_category = True
            matched_vod.append(vod_cat)

    is_genre = False
    for genre in GENRE_CATEGORIES:
        if normalize_cat(genre) in cat_normalized:
            is_genre = True
            break

    if is_live_category and (not is_vod_category or len(matched_live) >= len(matched_vod)):
        return "live", clean_category(category)

    if is_vod_category or is_genre:
        series_match = False
        for indicator in SERIES_INDICATORS:
            if indicator.lower() in name_lower or indicator.lower() in cat_normalized:
                series_match = True
                break

        if series_match or "serie" in name_lower or "série" in name_lower:
            return "series", clean_category(category)

        return "movie", clean_category(category)

    if any(x in name_lower for x in ["sinal", "hd", "fhd", "4k", "uhd", "sd", "alt", "h265"]):
        if any(x in cat_normalized for x in ["globo", "record", "band", "sbt", "rede", "abertos", "canais"]):
            return "live", clean_category(category)

    return "unknown", clean_category(category) if category else "unknown"


def parse_m3u(filepath: Path) -> list[dict]:
    entries = []
    current_extinf = None
    line_count = 0

    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line_count += 1
            line = line.strip()

            if not line:
                continue

            if line.startswith('#EXTM3U'):
                continue

            if line.startswith('#EXTINF:'):
                current_extinf = line
                continue

            if current_extinf and not line.startswith('#'):
                match = re.match(r'#EXTINF:-?\d+(?:\s+(.*?))?,(.*)$', current_extinf)
                if match:
                    attrs_str = match.group(1) or ""
                    display_name = match.group(2).strip()

                    attrs = {}
                    for attr_match in re.finditer(r'([\w-]+)="([^"]*)"', attrs_str):
                        attrs[attr_match.group(1)] = attr_match.group(2)

                    entry = {
                        "raw_name": display_name,
                        "name": display_name,
                        "tvg_id": attrs.get("tvg-id", ""),
                        "tvg_name": attrs.get("tvg-name", ""),
                        "tvg_logo": attrs.get("tvg-logo", ""),
                        "group_title": attrs.get("group-title", ""),
                        "stream_url": line,
                        "line_number": line_count - 1
                    }
                    entries.append(entry)

                current_extinf = None
                continue

            if line.startswith('#'):
                continue

    return entries


def sanitize_logo_url(url: str) -> str:
    if not url:
        return ""
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return ""
        query = parse_qs(parsed.query)
        sensitive_params = {"token", "key", "auth", "password", "secret", "sig", "signature", "username", "user"}
        for param in sensitive_params:
            if param in query:
                return ""
        return url
    except Exception:
        return ""


def generate_id(entry: dict, idx: int) -> str:
    if entry["tvg_id"]:
        return entry["tvg_id"]
    if entry["tvg_name"]:
        return hashlib.md5(entry["tvg_name"].encode()).hexdigest()[:12]
    raw = f"{entry['name']}|{entry['group_title']}|{idx}"
    return hashlib.md5(raw.encode()).hexdigest()[:12]


def build_catalog(entries: list[dict]) -> dict:
    live = []
    movies = []
    series = []
    episodes = []
    unknown = []
    promo = []
    adult = []

    categories_set = set()
    category_counts = defaultdict(int)

    # First pass: classify all entries
    classified = []
    for idx, entry in enumerate(entries):
        entry_type, category = classify_entry(
            entry["name"], entry["group_title"], entry["tvg_id"]
        )

        logo = sanitize_logo_url(entry["tvg_logo"])

        record = {
            "id": generate_id(entry, idx),
            "type": entry_type,
            "name": entry["name"],
            "category": category,
            "logo": logo,
            "tvg_id": entry["tvg_id"],
            "tvg_name": entry["tvg_name"],
        }

        if category:
            categories_set.add(category)
            category_counts[category] += 1

        classified.append((entry_type, record, entry))

    # Deduplicate by ID: keep highest quality (prefer FHD > HD > SD, H265)
    def quality_score(name: str) -> int:
        name_lower = name.lower()
        score = 0
        if "4k" in name_lower or "uhd" in name_lower:
            score += 100
        if "fhd" in name_lower:
            score += 50
        if "h265" in name_lower or "hevc" in name_lower:
            score += 30
        if "hd" in name_lower:
            score += 20
        if "sd" in name_lower:
            score += 5
        if "alt" in name_lower:
            score -= 10
        return score

    seen_ids = {}
    for entry_type, record, original in classified:
        rec_id = record["id"]
        if rec_id not in seen_ids:
            seen_ids[rec_id] = (entry_type, record, original)
        else:
            existing_type, existing_record, existing_original = seen_ids[rec_id]
            if quality_score(record["name"]) > quality_score(existing_record["name"]):
                seen_ids[rec_id] = (entry_type, record, original)

    # Second pass: assign deduplicated records to categories
    for entry_type, record, _ in seen_ids.values():
        if entry_type == "live":
            live.append(record)
        elif entry_type == "movie":
            movies.append(record)
        elif entry_type == "series":
            series.append(record)
        elif entry_type == "episode":
            episodes.append(record)
        elif entry_type == "promo":
            promo.append(record)
        elif entry_type == "adult":
            adult.append(record)
        else:
            unknown.append(record)

    categories_list = sorted([
        {"name": cat, "count": category_counts[cat]}
        for cat in categories_set
    ], key=lambda x: x["name"])

    return {
        "live": live,
        "movies": movies,
        "series": series,
        "episodes": episodes,
        "unknown": unknown,
        "promo": promo,
        "adult": adult,
        "categories": categories_list,
        "stats": {
            "total_input": len(entries),
            "live": len(live),
            "movies": len(movies),
            "series": len(series),
            "episodes": len(episodes),
            "unknown": len(unknown),
            "promo": len(promo),
            "adult": len(adult),
            "categories_count": len(categories_set),
            "entries_with_tvg_id": sum(1 for e in entries if e["tvg_id"]),
            "entries_without_tvg_id": sum(1 for e in entries if not e["tvg_id"]),
            "entries_with_logo": sum(1 for e in entries if e["tvg_logo"]),
            "entries_without_name": sum(1 for e in entries if not e["name"]),
            "duplicates_removed": len(entries) - len(seen_ids),
        }
    }


def write_json(data: dict, filepath: Path):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def validate_catalog(catalog: dict) -> dict:
    issues = {
        "duplicates": [],
        "missing_name": [],
        "missing_id": [],
        "missing_category": [],
        "stream_urls_present": False,
        "credentials_in_logos": [],
        "logo_url_issues": [],
        "input_output_match": False
    }

    all_records = []
    for key in ["live", "movies", "series", "episodes", "unknown", "promo", "adult"]:
        all_records.extend(catalog[key])

    seen_ids = set()
    for rec in all_records:
        if rec["id"] in seen_ids:
            issues["duplicates"].append(rec["id"])
        seen_ids.add(rec["id"])

        if not rec["name"]:
            issues["missing_name"].append(rec["id"])
        if not rec["id"]:
            issues["missing_id"].append(rec)
        if not rec["category"]:
            issues["missing_category"].append(rec["id"])

        if rec["logo"]:
            parsed = urlparse(rec["logo"])
            query = parse_qs(parsed.query)
            sensitive = {"token", "key", "auth", "password", "secret", "sig", "username", "user"}
            for param in sensitive:
                if param in query:
                    issues["credentials_in_logos"].append({"id": rec["id"], "param": param})

    issues["input_output_match"] = (
        catalog["stats"]["total_input"] ==
        sum(catalog["stats"][k] for k in ["live", "movies", "series", "episodes", "unknown", "promo", "adult"])
    )

    return issues


def main():
    print(f"Reading M3U from: {M3U_PATH}")
    entries = parse_m3u(M3U_PATH)
    print(f"Parsed {len(entries)} entries")

    print("Building catalog...")
    catalog = build_catalog(entries)

    print("Writing catalog files...")
    write_json(catalog["live"], CATALOG_DIR / "live.json")
    write_json(catalog["movies"], CATALOG_DIR / "movies.json")
    write_json(catalog["series"], CATALOG_DIR / "series.json")
    write_json(catalog["episodes"], CATALOG_DIR / "episodes.json")
    write_json(catalog["categories"], CATALOG_DIR / "categories.json")

    write_json(catalog["unknown"], METADATA_DIR / "unknown.json")
    write_json(catalog["promo"], METADATA_DIR / "promo.json")
    write_json(catalog["adult"], METADATA_DIR / "adult.json")

    epg_data = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "source_m3u": str(M3U_PATH),
        "note": "EPG data not available in M3U; requires separate XMLTV source"
    }
    write_json(epg_data, METADATA_DIR / "epg.json")

    catalog_info = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "source_m3u": str(M3U_PATH),
        "source_m3u_size_bytes": M3U_PATH.stat().st_size,
        "total_entries": catalog["stats"]["total_input"],
        "stats": catalog["stats"],
        "classification_rules": {
            "live_categories": list(LIVE_CATEGORIES),
            "vod_categories": list(VOD_CATEGORIES),
            "genre_categories": list(GENRE_CATEGORIES),
            "series_indicators": list(SERIES_INDICATORS),
            "adult_categories": list(ADULT_CATEGORIES),
            "promo_categories": list(PROMO_CATEGORIES)
        }
    }
    write_json(catalog_info, METADATA_DIR / "catalog-info.json")

    version_info = {
        "version": "1.0.0",
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "builder_script": "scripts/build_catalog.py",
        "m3u_source": "hebix_lista.m3u"
    }
    write_json(version_info, OUTPUT_DIR / "config" / "version.json")

    print("Validating catalog...")
    issues = validate_catalog(catalog)
    write_json(issues, METADATA_DIR / "validation-report.json")

    print("\n=== CATALOG SUMMARY ===")
    print(f"Total input entries: {catalog['stats']['total_input']}")
    print(f"Live channels: {catalog['stats']['live']}")
    print(f"Movies: {catalog['stats']['movies']}")
    print(f"Series: {catalog['stats']['series']}")
    print(f"Episodes: {catalog['stats']['episodes']}")
    print(f"Unknown: {catalog['stats']['unknown']}")
    print(f"Promo: {catalog['stats']['promo']}")
    print(f"Adult: {catalog['stats']['adult']}")
    print(f"Categories: {catalog['stats']['categories_count']}")
    print(f"Entries with tvg-id: {catalog['stats']['entries_with_tvg_id']}")
    print(f"Entries without tvg-id: {catalog['stats']['entries_without_tvg_id']}")

    print("\n=== VALISSSUES ===")
    for key, val in issues.items():
        if val:
            print(f"  {key}: {len(val) if isinstance(val, list) else val}")

    return catalog, issues


if __name__ == "__main__":
    main()