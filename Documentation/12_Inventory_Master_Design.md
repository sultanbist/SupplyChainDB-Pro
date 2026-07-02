# Inventory Master Design

## Objective

The Inventory Master represents the current stock position of products across warehouses.

Each inventory record represents the available quantity of one product in one warehouse.

This dataset supports inventory analytics, replenishment planning, and inventory valuation.

---

# Source

Products.csv

---

# Target

Data/Inventory.csv

---

# Business Rules

- Every inventory record belongs to one Product.
- Every inventory record belongs to one Warehouse.
- One product can exist in multiple warehouses.
- Stock quantities cannot be negative.
- Available Stock should generally be greater than Safety Stock.
- Reorder Level should always be greater than Safety Stock.

---

# Table Structure

| Column | Description |
|---------|-------------|
| ProductCode | Product Business Key |
| WarehouseCode | Warehouse Business Key |
| AvailableStock | Current Available Quantity |
| ReservedStock | Quantity Reserved |
| SafetyStock | Minimum Safety Stock |
| ReorderLevel | Reorder Trigger Level |
| UnitCost | Standard Product Cost |
| InventoryValue | AvailableStock × UnitCost |
| LastStockUpdate | Last Inventory Update Date |

---

# Warehouse Codes

- WH001
- WH002
- WH003

---

# Initial Volume

Approximate Records

300

(100 Products × 3 Warehouses)

---

# Output

Data/Inventory.csv