# 19_Fact_Sales_Design.md

# Fact Sales Design

**Project:** SupplyChainDB-Pro  
**Module:** Sales Fact Table  
**Schema:** fact  
**Table:** FactSales  

---

# 1. Objective

The FactSales table captures all sales transactions at the **transaction line level**.

Each record represents a single product sold within a sales order.

This enables detailed analysis of:
- Revenue trends
- Product performance
- Customer behavior
- Profitability (future enhancement)
- Time-based sales analysis

---

# 2. Grain Definition

The grain of this fact table is:

This ensures maximum flexibility for analytics and reporting.

---

# 3. Business Purpose

FactSales supports:

- Total sales revenue analysis
- Product-wise performance tracking
- Customer purchase behavior
- Time-series sales trends
- Regional and warehouse sales comparison
- Future profitability analysis

---

# 4. Source System

Sales data is generated using ETL scripts.

Source file:

---

# 5. Target Table

---

# 6. Fact Table Structure

| Column | Data Type | Description |
|--------|-----------|-------------|
| DateKey | int | FK to DimDate |
| ProductKey | int | FK to DimProduct |
| CustomerKey | int | FK to DimCustomer |
| WarehouseKey | int | FK to DimWarehouse |
| EmployeeKey | int | FK to DimEmployee |
| SalesOrderNumber | varchar | Business order identifier |
| Quantity | int | Units sold |
| UnitPrice | decimal | Selling price per unit |
| DiscountAmount | decimal | Discount applied |
| NetAmount | decimal | Final sales amount |
| CreatedDate | datetime | ETL load timestamp |

---

# 7. Business Keys

- SalesOrderNumber (Natural Key)
- ProductKey (Dimension Key)

---

# 8. Dimension Relationships

FactSales connects to:

---

# 9. Measures (KPIs)

The following measures will be used in analytics:

### Revenue Metrics
- NetAmount (primary revenue measure)
- Gross sales (Quantity × UnitPrice)

### Volume Metrics
- Quantity sold

### Discount Metrics
- DiscountAmount

---

# 10. Data Rules

- Quantity must be > 0
- UnitPrice must be ≥ 0
- NetAmount = (Quantity × UnitPrice) - DiscountAmount
- SalesOrderNumber must be unique per product line
- No null foreign keys allowed

---

# 11. ETL Flow

---

# 12. Design Principles

This fact table follows core data warehouse principles:

- Transaction-level granularity
- Fully conformed dimensions
- Surrogate key usage
- No duplicated business logic in reporting layer
- Star schema compliance

---

# 13. Future Enhancements

This model can later be extended with:

- Profit margin calculation
- Returns table (FactReturns)
- Promotion tracking
- Customer segmentation flags
- Channel-based sales tracking
- Multi-currency support

---

# 14. Expected Outcome

Once implemented, FactSales will enable:

- Complete sales dashboard in Power BI
- Revenue trend analysis
- Customer lifetime value modeling
- Product performance ranking
- Sales forecasting inputs

---

# 15. Summary

FactSales is the central analytics table for all revenue-based reporting in the SupplyChainDB-Pro project.

It connects all major dimensions and enables enterprise-grade analytical capabilities while maintaining a simple star schema design.