from pathlib import Path
import argparse
import csv
from decimal import Decimal
from statistics import median
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs"
D = Decimal

def records(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def series(path):
    rows = records(path)
    assert [int(r["repeat"]) for r in rows] == list(range(1, 11)), path
    values = [int(r["milliseconds"]) for r in rows]
    assert all(v >= 0 for v in values), path
    return values

def scalar(path):
    return int((ROOT / path).read_text(encoding="utf-8-sig").strip())

def stats(x):
    return D(sum(x)) / len(x), min(x), max(x), D(str(median(x)))

def sec(n):
    return f"{D(n) / 1000:.4f}"

local_path = "timing/lockbox-update-repeats-ms.csv"
cloud_path = "timing/cloud-lockbox-update-repeats-ms.csv"
fake_path = "timing/eso-local-update-repeats.csv"

def summary():
    lines = ["# Generated numerical summary", "",
             "Generated from repository timing files and the matrix transcribed from the thesis. Do not edit by hand.",
             "", "## Update series", "",
             "| Scenario | Repeats | Mean (s) | Min (s) | Max (s) | Median (s) |",
             "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for name, path in [("Local Lockbox", local_path), ("Cloud Lockbox", cloud_path), ("ESO fake", fake_path)]:
        x = series(path)
        a, b, c, d = stats(x)
        lines.append(f"| [{name}](../{path}) | {len(x)} | {sec(a)} | {sec(b)} | {sec(c)} | {sec(d)} |")
    lines += ["", "| Repeat | Local (ms) | Cloud (ms) |", "| ---: | ---: | ---: |"]
    for i, (a, b) in enumerate(zip(series(local_path), series(cloud_path)), 1):
        lines.append(f"| {i} | {a} | {b} |")
    lines += ["", "## Selected operation durations", "", "| Operation | Local (ms) | Cloud (ms) |", "| --- | ---: | ---: |"]
    for title, a, b in [
        ("First materialization", "timing/eso-lockbox-first-working-secret-ms.txt", "timing/cloud-eso-lockbox-first-working-secret-ms.txt"),
        ("ENV restart", "timing/demo-lockbox-env-restart-ms.txt", "timing/demo-cloud-lockbox-env-restart-ms.txt"),
        ("ESO restart recovery", "timing/eso-restart-restore-ms.txt", "timing/cloud-eso-restart-restore-ms.txt"),
        ("Access restored recovery", "timing/lockbox-access-restore-ms.txt", "timing/cloud-lockbox-access-restore-ms.txt")]:
        lines.append(f"| {title} | [{scalar(a)}](../{a}) | [{scalar(b)}](../{b}) |")
    lines += ["", "## Weighted comparison", "", "| Approach | Reported | Recalculated |", "| --- | ---: | ---: |"]
    for name, score, reported in scores():
        lines.append(f"| {name} | {reported} | {score:.2f} |")
    lines += ["", "Reported figures come from thesis table 7. The Sealed Secrets and SOPS differences are preserved and discussed in [comparison.md](comparison.md)."]
    return "\n".join(lines) + "\n"

def scores():
    rows = records("docs/criteria.csv")
    assert len(rows) == 8
    assert sum(int(r["weight_percent"]) for r in rows) == 100
    result = []
    for key, name, reported in [
        ("eso_lockbox", "ESO + Lockbox", "8.6"), ("vault", "Vault", "7.9"),
        ("sealed_secrets", "Sealed Secrets", "5.8"), ("sops", "SOPS", "5.1")]:
        assert all(1 <= int(r[key]) <= 10 for r in rows)
        value = sum(D(r["weight_percent"]) * D(r[key]) for r in rows) / 100
        result.append((name, value, reported))
    return result

def chart_start(w, h, title, subtitle):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">',
            f'<title>{escape(title)}</title><desc>{escape(subtitle)}</desc>',
            f'<rect width="{w}" height="{h}" rx="14" fill="#ffffff"/>',
            '<g font-family="system-ui,Segoe UI,sans-serif" fill="#172334">',
            f'<text x="30" y="35" font-size="21" font-weight="700">{escape(title)}</text>',
            f'<text x="30" y="58" font-size="12" fill="#526477">{escape(subtitle)}</text>']

def line_chart():
    w, h = 820, 420
    x0, y0, pw, ph = 70, 95, 708, 252
    s = chart_start(w, h, "Secret update latency", "ESO refresh interval: 60 s | 10 recorded runs per contour")
    def x(i): return x0 + (i - 1) * pw / 9
    def y(v): return y0 + ph - v * ph / 65
    for v in range(0, 61, 10):
        yy = y(v)
        s.append(f'<path d="M{x0} {yy:.2f}H{x0+pw}" stroke="#dbe4eb" stroke-width="1"/><text x="58" y="{yy+4:.2f}" text-anchor="end" font-size="11">{v}</text>')
    s.append(f'<path d="M{x0} {y0}V{y0+ph}H{x0+pw}" fill="none" stroke="#60758a"/><text x="27" y="{y0-12}" font-size="11">seconds</text>')
    for i in range(1, 11):
        s.append(f'<text x="{x(i):.2f}" y="{y0+ph+20}" text-anchor="middle" font-size="11">{i}</text>')
    for n, path, color in [(0, local_path, "#186c9c"), (1, cloud_path, "#b56824")]:
        vals = series(path)
        pts = [(x(i), y(v/1000)) for i, v in enumerate(vals, 1)]
        s.append('<polyline points="' + " ".join(f"{a:.2f},{b:.2f}" for a,b in pts) + f'" fill="none" stroke="{color}" stroke-width="3"/>')
        for a,b in pts:
            s.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="4" fill="{color}" stroke="white" stroke-width="1"/>')
    s.append('<text x="424" y="383" text-anchor="middle" font-size="12">Run number</text>')
    s.append('<circle cx="78" cy="401" r="5" fill="#186c9c"/><text x="90" y="405" font-size="12">Minikube + Lockbox</text><circle cx="272" cy="401" r="5" fill="#b56824"/><text x="284" y="405" font-size="12">Yandex MKS + Lockbox</text>')
    return "\n".join(s + ["</g></svg>", ""])

def bar_chart():
    s = chart_start(820, 310, "Weighted decision  model", "Recalculated from the thesis matrix | scale 0–10, not a universal product ranking")
    x0, pw = 195, 560
    for i in range(0, 11, 2):
        x = x0 + pw*i/10
        s.append(f'<path d="M{x:.1f} 84V270" stroke="#e1e8ed"/><text x="{x:.1f}" y="290" text-anchor="middle" font-size="12">{i}</text>')
    for i,(name,score,_) in enumerate(scores()):
        y = 93 + 45*i
        color = "#186c9c" if i == 0 else "#667c8f"
        s.append(f'<text x="180" y="{y+18}" text-anchor="end" font-size="14">{escape(name)}</text><rect x="{x0}" y="{y}" width="{float(score)*pw/10:.2f}" height="26" rx="4" fill="{color}"/><text x="{x0+float(score)*pw/10+9:.2f}" y="{y+18}" font-size="14" font-weight="600">{score:.2f}</text>')
    return "\n".join(s + ["</g></svg>", ""])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Compare generated files without writing")
    a = parser.parse_args()
    outputs = {"generated-summary.md": summary(), "assets/update-latency.svg": line_chart(), "assets/comparison.svg": bar_chart()}
    for name, text in outputs.items():
        p = DOC / name
        data = text.encode("utf-8")
        if a.check:
            if not p.is_file() or p.read_bytes() != data:
                raise SystemExit("Generated file mismatch: " + name)
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    print("PASS: verified 3 series, 8 criteria and 3 derived files")

if __name__ == "__main__":
    main()
