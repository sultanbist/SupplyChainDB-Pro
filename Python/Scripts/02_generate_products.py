"""
==============================================================
Project : SupplyChainDB-Pro
File    : 02_generate_products.py
Purpose : Generate Product Master Data
Author  : Sultan Singh
==============================================================
"""
import bootstrap
import pandas as pd
from pathlib import Path
from datetime import datetime

# ---------------------------------------------------------
# Project Paths
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "Data"
DATA_FOLDER.mkdir(exist_ok=True)

OUTPUT_FILE = DATA_FOLDER / "Products.csv"

# ---------------------------------------------------------
# Product Master
# ---------------------------------------------------------

products = [

# -------------------------
# Raw Materials
# -------------------------

("RM-0001","Mild Steel Sheet","Raw Material","Steel","Apex Metals","Kg",450,"2022-01-01","Active"),
("RM-0002","Stainless Steel Rod","Raw Material","Steel","Apex Metals","Kg",620,"2022-01-01","Active"),
("RM-0003","Aluminium Casting","Raw Material","Casting","MetalCast","Nos",380,"2022-01-01","Active"),
("RM-0004","Copper Wire","Raw Material","Electrical","ElectroCopper","Metres",190,"2022-01-01","Active"),
("RM-0005","Rubber Seal","Raw Material","Rubber","SealTech","Nos",35,"2022-01-01","Active"),
("RM-0006","Ball Bearing","Raw Material","Mechanical","SKF","Nos",125,"2022-01-01","Active"),
("RM-0007","Industrial Paint","Raw Material","Paint","Asian Industrial","Litres",210,"2022-01-01","Active"),
("RM-0008","Steel Fasteners","Raw Material","Hardware","Unbrako","Nos",12,"2022-01-01","Active"),
("RM-0009","Hydraulic Hose","Raw Material","Hydraulics","Parker","Metres",280,"2022-01-01","Active"),
("RM-0010","Lubricating Oil","Raw Material","Lubricant","Shell","Litres",340,"2022-01-01","Active"),

# -------------------------
# Components
# -------------------------

("CP-0001","Electric Motor","Component","Motor","Siemens","Nos",4800,"2022-06-01","Active"),
("CP-0002","PLC Controller","Component","Automation","Siemens","Nos",9500,"2022-06-01","Active"),
("CP-0003","Pressure Sensor","Component","Sensor","Honeywell","Nos",1800,"2022-06-01","Active"),
("CP-0004","Solenoid Valve","Component","Valve","SMC","Nos",1500,"2022-06-01","Active"),
("CP-0005","Control Relay","Component","Electrical","Schneider","Nos",650,"2022-06-01","Active"),

# -------------------------
# Work In Progress
# -------------------------

("WIP-0001","Pump Housing Assembly","WIP","Assembly","Apex","Nos",2200,"2023-01-01","Active"),
("WIP-0002","Gearbox Sub Assembly","WIP","Assembly","Apex","Nos",2800,"2023-01-01","Active"),
("WIP-0003","Valve Body Assembly","WIP","Assembly","Apex","Nos",1700,"2023-01-01","Active"),
("WIP-0004","Motor Mount Assembly","WIP","Assembly","Apex","Nos",1200,"2023-01-01","Active"),
("WIP-0005","Control Panel Wiring Kit","WIP","Electrical","Apex","Nos",900,"2023-01-01","Active"),

# -------------------------
# Finished Goods
# -------------------------

("FG-0001","Hydraulic Pump","Finished Goods","Pump","Apex","Nos",8500,"2024-01-01","Active"),
("FG-0002","Industrial Valve","Finished Goods","Valve","Apex","Nos",6200,"2024-01-01","Active"),
("FG-0003","Gearbox Assembly","Finished Goods","Gearbox","Apex","Nos",11500,"2024-01-01","Active"),
("FG-0004","Conveyor Roller","Finished Goods","Material Handling","Apex","Nos",3400,"2024-01-01","Active"),
("FG-0005","Hydraulic Cylinder","Finished Goods","Hydraulics","Apex","Nos",7200,"2024-01-01","Active"),
("FG-0006","Air Compressor","Finished Goods","Compressor","Apex","Nos",18500,"2024-01-01","Active"),
("FG-0007","Electric Actuator","Finished Goods","Automation","Apex","Nos",9800,"2024-01-01","Active"),
("FG-0008","Control Panel","Finished Goods","Electrical","Apex","Nos",12500,"2024-01-01","Active"),
("FG-0009","Industrial Fan","Finished Goods","HVAC","Apex","Nos",5600,"2024-01-01","Active"),
("FG-0010","Material Handling Unit","Finished Goods","Material Handling","Apex","Nos",28500,"2024-01-01","Active")

]

# ---------------------------------------------------------
# Create DataFrame
# ---------------------------------------------------------

df = pd.DataFrame(
    products,
    columns=[
        "ProductCode",
        "ProductName",
        "Category",
        "SubCategory",
        "Brand",
        "UnitOfMeasure",
        "StandardCost",
        "LaunchDate",
        "Status"
    ]
)

# Warehouse metadata

df["CreatedDate"] = datetime.now().strftime("%Y-%m-%d")
df["ModifiedDate"] = datetime.now().strftime("%Y-%m-%d")

# ---------------------------------------------------------
# Validation
# ---------------------------------------------------------

assert df["ProductCode"].is_unique
assert df["ProductName"].is_unique
assert df.isnull().sum().sum() == 0

# ---------------------------------------------------------
# Export CSV
# ---------------------------------------------------------

df.to_csv(OUTPUT_FILE, index=False)

# ---------------------------------------------------------
# Summary
# ---------------------------------------------------------

print("="*55)
print("Product Master Generated Successfully")
print("="*55)
print(f"Total Products : {len(df)}")
print(f"Output File    : {OUTPUT_FILE}")
print("="*55)