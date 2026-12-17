"""ARA 1362 Regional Culinary Archive — records & metadata (stdlib only)."""
import json
from collections import Counter

PORTA = 13620
VERSAO = "1.0.0"
FIELDS = ["id", "title", "region", "year", "source", "ingredients", "preservation", "notes"]


def completeness(record):
    present = [f for f in FIELDS if record.get(f) not in (None, "", [])]
    return round(len(present) / len(FIELDS) * 100, 1), [f for f in FIELDS if f not in present]


def validate(record):
    problems = []
    if not record.get("id"):
        problems.append("missing id")
    if not record.get("title"):
        problems.append("missing title")
    year = record.get("year")
    if year is not None and not (1500 <= int(year) <= 2026):
        problems.append("year out of range")
    if record.get("ingredients") is not None and not isinstance(record["ingredients"], list):
        problems.append("ingredients must be a list")
    return problems


def archive(records):
    ids = Counter(r.get("id") for r in records if r.get("id"))
    duplicates = sorted(i for i, c in ids.items() if c > 1)
    items = []
    for r in records:
        score, missing = completeness(r)
        items.append({
            "id": r.get("id", ""), "title": r.get("title", ""), "region": r.get("region", ""),
            "year": r.get("year"), "completeness": score, "missing": missing,
            "problems": validate(r),
        })
    items.sort(key=lambda i: i["completeness"], reverse=True)
    decades = Counter(f"{int(r['year']) // 10 * 10}s" for r in records if r.get("year"))
    regions = Counter(r.get("region", "?") for r in records)
    average = round(sum(i["completeness"] for i in items) / len(items), 1) if items else 0.0
    return {
        "total": len(records), "items": items, "duplicates": duplicates,
        "average_completeness": average,
        "decades": [{"decade": d, "count": decades[d]} for d in sorted(decades)],
        "regions": [{"region": r, "count": regions[r]} for r in sorted(regions)],
    }


def demo_records():
    return [
        {"id": "RC-001", "title": "Tacacá dockside card", "region": "North", "year": 1974,
         "source": "Belém market notebook", "ingredients": ["tucupi", "jambu", "shrimp"],
         "preservation": "digitized card", "notes": "Served in cuia bowl."},
        {"id": "RC-002", "title": "Acarajé vendor ledger", "region": "Northeast", "year": 1963,
         "source": "Salvador street vendors", "ingredients": ["black-eyed peas", "dendê oil"],
         "preservation": "oral history transcript", "notes": ""},
        {"id": "RC-003", "title": "Barreado clay-pot note", "region": "South", "year": 1968,
         "source": "Paraná coast families", "ingredients": ["beef", "cassava flour"],
         "preservation": "photographed note", "notes": "Sealed pot, slow fire."},
        {"id": "RC-004", "title": "Pequi harvest diary", "region": "Central-West", "year": 1985,
         "source": "Goiás harvest diaries", "ingredients": ["pequi", "rice"],
         "preservation": "", "notes": ""},
        {"id": "RC-005", "title": "Moqueca capixaba card", "region": "Southeast", "year": 1979,
         "source": "Vitória fishing families", "ingredients": ["fish", "tomato", "coriander"],
         "preservation": "digitized card", "notes": "Black clay pot, no dendê."},
        {"id": "RC-005", "title": "Moqueca duplicate scan", "region": "Southeast", "year": 1979,
         "source": "Vitória fishing families", "ingredients": ["fish"],
         "preservation": "duplicate scan", "notes": "Same card scanned twice."},
    ]


def demo_text():
    a = archive(demo_records())
    lines = [
        "ARA 1362 Regional Culinary Archive — demo (fixed fictional data, reference 2026-12-17)",
        f"Archive: {a['total']} records · average completeness {a['average_completeness']}% · duplicates: {', '.join(a['duplicates']) or 'none'}",
    ]
    for i in a["items"]:
        miss = f" missing {', '.join(i['missing'])}" if i["missing"] else " complete"
        lines.append(f"- {i['id']} {i['title']} ({i['region']}, {i['year']}) {i['completeness']}%{miss}")
    lines.append("By decade: " + ", ".join(f"{d['decade']} x{d['count']}" for d in a["decades"]))
    return "\n".join(lines) + "\n"


def grafico_svg():
    a = archive(demo_records())
    maxc = max((d["count"] for d in a["decades"]), default=1)
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" font-family="sans-serif">',
        '<rect width="800" height="420" fill="#07170d"/>',
        '<text x="40" y="48" font-size="26" fill="#f0fdf4">ARA 1362 — records per decade</text>',
    ]
    for idx, d in enumerate(a["decades"]):
        y = 84 + idx * 62
        w = int(d["count"] / maxc * 520)
        color = "#22c55e" if idx % 2 == 0 else "#a3e635"
        parts.append(f'<text x="40" y="{y + 20}" font-size="16" fill="#bbf7d0">{d["decade"]}</text>')
        parts.append(f'<rect x="40" y="{y + 28}" width="{w}" height="22" rx="11" fill="{color}"/>')
        parts.append(f'<text x="{52 + w}" y="{y + 45}" font-size="16" fill="#f0fdf4">{d["count"]}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def parse_records(data):
    records = json.loads(data)
    if not isinstance(records, list) or not records:
        raise ValueError("no records found")
    return records
