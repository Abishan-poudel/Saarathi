from pathlib import Path

data = Path()
files = sorted(data.glob("*.csv"))
for f in files:
    print(f.name, f.stat().st_size, "bytes")

all_csv = list(data.rglob("*.csv"))
