# Fact Inventory Snapshot Design

## Objective

The FactInventorySnapshot table stores the latest inventory balance for every
product in every warehouse.

Unlike FactInventoryMovement, which records every inventory transaction,
FactInventorySnapshot represents the current inventory position at a specific
point in time.

---

# Grain

One record per:

- Product
- Warehouse
- Snapshot Date

---

# Business Purpose

Supports:

- Inventory Valuation
- Current Stock Reporting
- Safety Stock Monitoring
- Reorder Planning
- Warehouse Inventory Analysis

---

# Source

Data/Inventory.csv

---

# Target

fact.FactInventorySnapshot

---

# Table Structure

| Column | Description |
|---------|-------------|
| SnapshotKey | Surrogate Key |
| ProductKey | FK → dim.DimProduct |
| WarehouseKey | FK → dim.DimWarehouse |
| SnapshotDate | Inventory Snapshot Date |
| AvailableStock | Current Available Stock |
| ReservedStock | Reserved Quantity |
| SafetyStock | Safety Stock |
| ReorderLevel | Reorder Trigger Level |
| UnitCost | Product Unit Cost |
| InventoryValue | AvailableStock × UnitCost |

---

# Refresh Strategy

Full Refresh

(Delete existing records and reload snapshot)

---

# Initial Volume

90 Records