# Product ETL Design

## Objective

Load the generated Product Master from Products.csv into dim.DimProduct.

The Product Dimension is a core dimension used by all inventory, purchasing,
production, and sales fact tables.

---

# Source

Data/Products.csv

---

# Target

dim.DimProduct

---

# ETL Steps

1. Verify Products.csv exists.
2. Read CSV using Pandas.
3. Validate mandatory columns.
4. Connect to SQL Server.
5. Delete existing records.
6. Reset identity.
7. Load records into dim.DimProduct.
8. Display execution summary.

---

# Refresh Strategy

Full Refresh

---

# Error Handling

- Missing source file
- SQL connection failure
- Invalid column structure
- Data load errors

---

# Expected Volume

30 Products