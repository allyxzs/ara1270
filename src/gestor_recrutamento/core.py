"""Recruitment funnel indicators from aggregate stage counts (no personal data)."""

def analyze(stages):
    if not stages or len(stages) < 2:
        raise ValueError("need at least two stages")
    items = []
    for i, s in enumerate(stages):
        name, cand, days = s.get("name"), s.get("candidates"), s.get("avg_days", 0)
        if not name or not isinstance(cand, (int, float)) or cand < 0 or days < 0:
            raise ValueError(f"invalid stage {s!r}")
        conv = 100.0 if i == 0 else (round(cand / stages[i-1]["candidates"] * 100, 1)
                                     if stages[i-1]["candidates"] else 0.0)
        items.append({"label": name, "value": cand, "conv": conv, "days": days,
                       "pct": round(cand / stages[0]["candidates"] * 100, 1) if stages[0]["candidates"] else 0.0})
    first, last = stages[0]["candidates"], stages[-1]["candidates"]
    bottleneck = min(items[1:], key=lambda x: x["conv"])
    return {
        "applicants": first, "hired": last,
        "hire_rate_pct": round(last / first * 100, 1) if first else 0.0,
        "bottleneck": bottleneck["label"], "bottleneck_conv_pct": bottleneck["conv"],
        "total_avg_days": sum(s.get("avg_days", 0) for s in stages),
        "drop_off": first - last, "items": items,
    }

DEMO_STAGES = [
    {"name": "Applied", "candidates": 420, "avg_days": 2},
    {"name": "Screened", "candidates": 210, "avg_days": 4},
    {"name": "Interview", "candidates": 84, "avg_days": 7},
    {"name": "Final", "candidates": 28, "avg_days": 5},
    {"name": "Offer", "candidates": 14, "avg_days": 3},
    {"name": "Hired", "candidates": 11, "avg_days": 2},
]

def demo():
    return analyze(DEMO_STAGES)

def demo_payload():
    d = demo()
    return {"kpis": [str(d["applicants"]), f'{d["hire_rate_pct"]}%',
                      f'{d["bottleneck"]} · {d["bottleneck_conv_pct"]}%'],
            "items": d["items"], "summary": d}

def grafico_svg():
    d = demo(); mx = max(i["value"] for i in d["items"]) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="460" viewBox="0 0 880 460">',
           '<rect width="880" height="460" fill="#04141f"/>',
           '<text x="40" y="48" font-family="sans-serif" font-size="26" fill="#f1f5f9">ARA 1270 — candidates by stage</text>']
    for i, it in enumerate(d["items"]):
        y = 84 + i * 60; w = int(500 * it["value"] / mx)
        out.append(f'<text x="40" y="{y+20}" font-family="sans-serif" font-size="17" fill="#cbd5e1">{it["label"]}</text>')
        out.append(f'<rect x="220" y="{y}" width="{w}" height="26" rx="13" fill="#38bdf8"/>')
        out.append(f'<text x="{232+w}" y="{y+20}" font-family="sans-serif" font-size="17" fill="#f1f5f9">{it["value"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
