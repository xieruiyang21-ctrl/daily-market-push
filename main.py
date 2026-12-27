import urllib.request, json, datetime

# 关注的标的：改这里就能增删
SYMBOLS = ["SOXL", "SPY", "QQQ", "^VIX"]

def fetch(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}?range=5d&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.load(r)
    result = data["chart"]["result"][0]
    closes = [c for c in result["indicators"]["quote"][0]["close"] if c]
    return closes[-1], closes[-2]

lines = [f"# 美股日报 {datetime.date.today()}", ""]
for s in SYMBOLS:
    try:
        last, prev = fetch(s)
        pct = (last - prev) / prev * 100
        arrow = "▲" if pct >= 0 else "▼"
        lines.append(f"- **{s}**: {last:.2f} {arrow} {pct:+.2f}%")
    except Exception as e:
        lines.append(f"- **{s}**: 获取失败 ({e})")

report = "\n".join(lines)
print(report)
with open("report.md", "w", encoding="utf-8") as f:
    f.write(report)
