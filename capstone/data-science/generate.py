
from pathlib import Path
from datetime import datetime, timedelta
import csv
import random

# Find the data folder
base = Path(__file__).resolve().parent
data_folder = base / "data"
data_folder.mkdir(exist_ok=True)

# Reproducible random data
rng = random.Random(4031)

categories = [
    "Network",
    "Login and Access",
    "Printers and Labels",
    "Scanners",
    "Dispatch Application"
]

start = datetime(2026, 7, 1)
rows = []

# Generate 12,000 fictional tickets
for i in range(12000):
    category = rng.choice(categories)

    created = start + timedelta(
        days=rng.randrange(120),
        hours=rng.randrange(8, 19)
    )

    status = "closed" if rng.random() < 0.85 else "open"

    if status == "closed":
        resolution_hours = round(
            rng.lognormvariate(1.2, 0.8), 2
        )
        resolved = created + timedelta(
            hours=resolution_hours
        )
        resolved_at = resolved.isoformat()
    else:
        resolution_hours = ""
        resolved_at = ""

    rows.append({
        "id": i + 1,
        "title": category + " support ticket",
        "category": category,
        "status": status,
        "created_at": created.isoformat(),
        "resolved_at": resolved_at,
        "resolution_hours": resolution_hours
    })

output = data_folder / "generated.csv"

with output.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "id",
            "title",
            "category",
            "status",
            "created_at",
            "resolved_at",
            "resolution_hours"
        ]
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"Created {len(rows)} tickets")
print(f"Saved to {output}")
