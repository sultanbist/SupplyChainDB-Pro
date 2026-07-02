# 14_Inventory_ETL.md

# Inventory Snapshot ETL Design

## Project

**SupplyChainDB-Pro**

---

# Objective

Load inventory snapshot data from the generated CSV file into the SQL Server fact table.

The ETL process performs dimension lookups, validates data integrity, and loads inventory balances into the warehouse.

---

# Source

**File**

```
Data/Inventory.csv
```

---

# Source Columns

| Source Column | Data Type |
|--------------|-----------|
| ProductCode | varchar |
| WarehouseCode | varchar |
| AvailableStock | int |
| ReservedStock | int |
| SafetyStock | int |
| ReorderLevel | int |
| UnitCost | decimal |
| InventoryValue | decimal |
| LastStockUpdate | date |

---

# Target

```
fact.FactInventorySnapshot
```

---

# Target Columns

| Target Column | Data Type |
|--------------|-----------|
| SnapshotKey | Identity |
| ProductKey | int |
| WarehouseKey | int |
| SnapshotDate | date |
| AvailableStock | int |
| ReservedStock | int |
| SafetyStock | int |
| ReorderLevel | int |
| UnitCost | decimal |
| InventoryValue | decimal |

---

# Source to Target Mapping

| Source | Lookup / Transformation | Target |
|---------|------------------------|---------|
| ProductCode | Lookup DimProduct | ProductKey |
| WarehouseCode | Lookup DimWarehouse | WarehouseKey |
| LastStockUpdate | Convert to Date | SnapshotDate |
| AvailableStock | Direct | AvailableStock |
| ReservedStock | Direct | ReservedStock |
| SafetyStock | Direct | SafetyStock |
| ReorderLevel | Direct | ReorderLevel |
| UnitCost | Direct | UnitCost |
| InventoryValue | Direct | InventoryValue |

---

# Lookup Tables

## Product Lookup

```
dim.DimProduct
```

Join using

```
ProductCode
```

Return

```
ProductKey
```

---

## Warehouse Lookup

```
dim.DimWarehouse
```

Join using

```
WarehouseCode
```

Return

```
WarehouseKey
```

---

# ETL Process

1. Read Inventory.csv
2. Validate required columns
3. Lookup ProductKey
4. Lookup WarehouseKey
5. Convert LastStockUpdate to SnapshotDate
6. Validate lookup results
7. Delete existing records
8. Load FactInventorySnapshot
9. Commit transaction
10. Log execution summary

---

# Validation Rules

## Required Columns

- ProductCode
- WarehouseCode
- AvailableStock
- ReservedStock
- SafetyStock
- ReorderLevel
- UnitCost
- InventoryValue
- LastStockUpdate

---

## Product Validation

Every ProductCode must exist in DimProduct.

If not found:

- Stop ETL
- Display missing ProductCodes

---

## Warehouse Validation

Every WarehouseCode must exist in DimWarehouse.

If not found:

- Stop ETL
- Display missing WarehouseCodes

---

## Inventory Validation

- AvailableStock ≥ 0
- ReservedStock ≥ 0
- SafetyStock ≥ 0
- ReorderLevel ≥ 0
- UnitCost ≥ 0
- InventoryValue ≥ 0

---

# Error Handling

The ETL stops when:

- Source file is missing
- Required columns are missing
- Product lookup fails
- Warehouse lookup fails
- SQL connection fails
- Load fails

All exceptions are logged.

---

# Performance Considerations

- Single transaction
- Bulk insert using pandas `to_sql()`
- Multi-row insert (`method='multi'`)
- Identity column managed by SQL Server

---

# Output

Rows successfully loaded into

```
fact.FactInventorySnapshot
```

---

# Dependencies

- Core.config
- Core.database
- Core.logger
- pandas
- SQLAlchemy

---

# Script

```
Python/Scripts/09_load_inventory.py
```