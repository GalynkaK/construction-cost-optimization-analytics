import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

print(f"Data folder created at: {DATA_DIR}")

# -------------------------------
# 1. PROJECTS
# -------------------------------
projects = pd.DataFrame({
    "project_id": [1, 2, 3, 4, 5],
    "project_name": [
        "Green Heights Residential Complex",
        "Sunrise Apartments",
        "RiverView Residence",
        "Skyline Towers",
        "Park Avenue Homes"
    ],
    "location": [
        "Kyiv", "Lviv", "Odesa", "Dnipro", "Khmelnytskyi"
    ],
    "start_date": [
        "2024-01-15", "2024-03-01", "2024-02-10",
        "2024-04-05", "2024-05-12"
    ],
    "planned_end_date": [
        "2025-12-31", "2025-10-30", "2025-11-20",
        "2026-01-15", "2025-09-30"
    ],
    "budget": [
        25000000, 18000000, 22000000, 30000000, 15000000
    ]
})

projects.to_csv(DATA_DIR / "projects.csv", index=False)

# -------------------------------
# 2. ESTIMATES
# -------------------------------
materials = [
    "Concrete", "Cement", "Steel Rebar", "Bricks", "Sand",
    "Gravel", "Glass Panels", "Insulation", "Drywall",
    "Electrical Cables", "Plumbing Pipes", "Ceramic Tiles",
    "Paint", "Aluminum Frames", "Roofing Materials"
]

estimates_data = []
estimate_id = 1

for project_id in projects["project_id"]:
    for material in random.sample(materials, 6):
        planned_quantity = random.randint(500, 5000)
        planned_unit_price = round(random.uniform(10, 500), 2)

        estimates_data.append([
            estimate_id,
            project_id,
            material,
            planned_quantity,
            planned_unit_price
        ])
        estimate_id += 1

estimates = pd.DataFrame(estimates_data, columns=[
    "estimate_id", "project_id", "material",
    "planned_quantity", "planned_unit_price"
])

estimates.to_csv(DATA_DIR / "estimates.csv", index=False)

# -------------------------------
# 3. ACTUAL COSTS
# -------------------------------
suppliers = [
    "BuildSupply Ltd", "SteelWorks Inc", "CementPro",
    "GlassTech", "ElectroMax", "PipeFlow",
    "InsulTech", "BrickMaster", "ColorWorld", "TileHouse"
]

actual_costs_data = []
cost_id = 1

for _, row in estimates.iterrows():
    quantity = row["planned_quantity"] * random.uniform(0.9, 1.1)
    unit_price = row["planned_unit_price"] * random.uniform(0.95, 1.25)

    purchase_date = datetime(2024, 1, 1) + timedelta(
        days=random.randint(0, 365)
    )

    actual_costs_data.append([
        cost_id,
        row["project_id"],
        row["material"],
        random.choice(suppliers),
        purchase_date.strftime("%Y-%m-%d"),
        round(quantity, 2),
        round(unit_price, 2)
    ])
    cost_id += 1

actual_costs = pd.DataFrame(actual_costs_data, columns=[
    "cost_id", "project_id", "material", "supplier",
    "purchase_date", "quantity", "unit_price"
])

actual_costs.to_csv(DATA_DIR / "actual_costs.csv", index=False)

# -------------------------------
# 4. TIMELINE
# -------------------------------
phases = [
    "Foundation", "Structural Works", "Roofing",
    "Electrical Works", "Plumbing", "Finishing"
]

contractors = [
    "Alpha Construction", "Beta Builders", "Gamma Roofing",
    "Delta Interiors", "Omega Construction", "ElectroMax"
]

timeline_data = []
timeline_id = 1

for project_id in projects["project_id"]:
    start_date = datetime(2024, 1, 1)

    for phase in phases:
        planned_start = start_date + timedelta(days=random.randint(0, 60))
        planned_end = planned_start + timedelta(days=random.randint(30, 120))

        delay = random.randint(0, 20)
        actual_start = planned_start + timedelta(days=random.randint(0, 5))
        actual_end = planned_end + timedelta(days=delay)

        timeline_data.append([
            timeline_id,
            project_id,
            phase,
            random.choice(contractors),
            planned_start.strftime("%Y-%m-%d"),
            actual_start.strftime("%Y-%m-%d"),
            planned_end.strftime("%Y-%m-%d"),
            actual_end.strftime("%Y-%m-%d")
        ])
        timeline_id += 1

timeline = pd.DataFrame(timeline_data, columns=[
    "timeline_id", "project_id", "phase", "contractor",
    "planned_start", "actual_start",
    "planned_end", "actual_end"
])

timeline.to_csv(DATA_DIR / "timeline.csv", index=False)

print("✅ Data successfully generated in the 'data' folder!")