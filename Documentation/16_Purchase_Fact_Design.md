# 16_Purchase_Fact_Design.md

---

# Purchase Fact Table Design

**Project:** SupplyChainDB-Pro

**Module:** Sprint 3 – Purchase Transactions

**Table Name:** `fact.FactPurchase`

---

# 1. Objective

The **FactPurchase** table stores purchase transactions representing goods procured from suppliers. It is one of the primary transactional fact tables in the SupplyChain data warehouse.

This table enables procurement analytics such as:

* Purchase Spend
* Supplier Performance
* Purchase Trends
* Unit Cost Analysis
* Lead Time Analysis
* Monthly Procurement
* Category-wise Procurement
* Inventory Replenishment Analysis

---

# 2. Business Process

The purchasing process follows the sequence below:

Supplier

↓

Purchase Order

↓

Goods Receipt

↓

Inventory Update

↓

Supplier Payment

For this project, the warehouse records the completed purchase transaction after the goods have been received.

---

# 3. Grain

**One record represents one purchased product on one purchase order for one warehouse on one purchase date.**

Example:

| PurchaseNumber | Product | Warehouse | Supplier        |
| -------------- | ------- | --------- | --------------- |
| PO100125       | Laptop  | Mumbai WH | ABC Electronics |

If a purchase order contains five different products, it will generate five rows in the fact table.

---

# 4. Fact Table Schema

| Column           | Data Type     | Description                   |
| ---------------- | ------------- | ----------------------------- |
| PurchaseKey      | INT IDENTITY  | Primary Key                   |
| PurchaseNumber   | VARCHAR(30)   | Purchase Order Number         |
| PurchaseDateKey  | INT           | FK → DimDate                  |
| SupplierKey      | INT           | FK → DimSupplier              |
| ProductKey       | INT           | FK → DimProduct               |
| WarehouseKey     | INT           | FK → DimWarehouse             |
| OrderedQuantity  | INT           | Quantity Ordered              |
| ReceivedQuantity | INT           | Quantity Received             |
| UnitCost         | DECIMAL(18,2) | Cost per Unit                 |
| TotalCost        | DECIMAL(18,2) | ReceivedQuantity × UnitCost   |
| LeadTimeDays     | INT           | Delivery Lead Time            |
| PurchaseStatus   | VARCHAR(20)   | Completed, Partial, Cancelled |
| CreatedDate      | DATETIME2     | ETL Load Timestamp            |

---

# 5. Dimension Relationships

| Dimension    | Foreign Key     |
| ------------ | --------------- |
| DimDate      | PurchaseDateKey |
| DimSupplier  | SupplierKey     |
| DimProduct   | ProductKey      |
| DimWarehouse | WarehouseKey    |

This creates the following star schema relationship:

```
                 DimDate
                    |
                    |
DimSupplier ---- FactPurchase ---- DimProduct
                    |
                    |
              DimWarehouse
```

---

# 6. Measures

The primary business measures are:

* OrderedQuantity
* ReceivedQuantity
* UnitCost
* TotalCost
* LeadTimeDays

These measures support procurement reporting and KPI calculations.

---

# 7. Business Rules

* Every purchase references a valid supplier.
* Every purchase references a valid product.
* Every purchase references a valid warehouse.
* Purchase date must exist in DimDate.
* Ordered quantity must be greater than zero.
* Received quantity cannot exceed ordered quantity.
* Unit cost must be positive.
* Total cost = Received Quantity × Unit Cost.
* Lead time is measured in calendar days.
* Purchase status must be one of:

  * Completed
  * Partial
  * Cancelled

---

# 8. Sample Data

| PurchaseNumber | Supplier | Product | Qty | Unit Cost | Total Cost |
| -------------- | -------- | ------- | --: | --------: | ---------: |
| PO100001       | SUP001   | PRD001  | 120 |    450.00 |  54,000.00 |
| PO100002       | SUP003   | PRD015  |  75 |    180.00 |  13,500.00 |
| PO100003       | SUP002   | PRD041  |  40 |    820.00 |  32,800.00 |

---

# 9. Expected Volume

| Environment | Estimated Rows |
| ----------- | -------------: |
| Development |      500–2,000 |
| Testing     |        10,000+ |
| Production  |       Millions |

The ETL process should therefore support efficient bulk loading.

---

# 10. Indexing Strategy

### Clustered Index

* PurchaseKey

### Non-Clustered Indexes

* PurchaseDateKey
* SupplierKey
* ProductKey
* WarehouseKey
* PurchaseNumber

These indexes support common analytical queries and joins.

---

# 11. ETL Flow

```
Generate Purchase Data
          │
          ▼
Purchase.csv
          │
          ▼
Lookup Surrogate Keys
          │
          ▼
Transform Data
          │
          ▼
Load fact.FactPurchase
```

---

# 12. Future Enhancements

The design can be extended with:

* Purchase Order Date
* Expected Delivery Date
* Actual Delivery Date
* Invoice Number
* Currency
* Discount Amount
* Tax Amount
* Freight Cost
* Buyer (Employee)
* Approval Status
* Vendor Rating

These attributes are intentionally excluded from the current implementation to keep Sprint 3 focused while maintaining an extensible enterprise design.
