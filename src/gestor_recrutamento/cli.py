import json, sys
from .core import analyze, demo, grafico_svg
from .server import serve

TITLES = {"en": "Recruitment Manager", "pt": "Gestor de Recrutamento", "es": "Gestor de Reclutamiento"}

def show(d, lang):
    print(f"ARA 1270 — {TITLES[lang]} (demo, 2026-12-17)")
    for it in d["items"]:
        print(f"- {it['label']:<10} {it['value']:>4} candidates  conv {it['conv']:>5}%  {it['days']} avg days")
    print(f"hire rate {d['hire_rate_pct']}% · bottleneck {d['bottleneck']} ({d['bottleneck_conv_pct']}%) · {d['total_avg_days']} avg days total")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args) and args[i+1] in TITLES:
            lang = args[i+1]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1270 1.0.0")
        elif cmd == "demo":
            show(demo(), lang)
        elif cmd == "funil":
            if len(args) < 2:
                print("usage: ara1270 funil exemplo/candidatos.json", file=sys.stderr); return 2
            with open(args[1], encoding="utf-8") as f:
                show(analyze(json.load(f)["stages"]), lang)
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8", newline="\n") as f:
                f.write(grafico_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | funil <file> | grafico [out] | serve | --version [--lang en|pt|es]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
