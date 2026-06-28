# Logical Data Model

## Objective

The Logical Data Model defines how business processes are represented within the data warehouse. It identifies the fact and dimension tables, establishes the relationships between them, and defines the level of detail (grain) for each fact table.

This model follows the Star Schema approach based on Kimball dimensional modeling principles, enabling efficient reporting, analytics, and Power BI dashboard development.

---

# Business Processes

| Business Process | Description | Fact Table |
|------------------|-------------|------------|
| Purchasing | Tracks procurement of raw materials from suppliers | FactPurchase |
| Sales | Records customer sales orders and shipments | FactSales |
| Inventory Transactions | Captures every inventory movement such as receipts, issues, transfers, and adjustments | FactInventoryMovement |
| Inventory Position | Stores daily inventory balances for each product and warehouse | FactInventorySnapshot |
| Manufacturing | Tracks production orders and manufacturing output | FactProduction |

---

# Dimension Tables

| Dimension | Description |
|------------|-------------|
| DimDate | Calendar information for reporting and time-based analysis |
| DimProduct | Product master containing product attributes and categorization |
| DimSupplier | Supplier master information |
| DimCustomer | Customer master information |
| DimWarehouse | Warehouse locations and storage details |
| DimEmployee | Employees responsible for purchasing, sales, or production |
| DimProductionLine | Manufacturing lines where products are produced |

---

# Fact Tables

| Fact Table 		| Description					 |
|------------		|-------------					 |
| FactPurchase 		| Purchase order transactions and receipts	 |
| FactSales 		| Sales order transactions and shipments	 |
| FactInventoryMovement | Inventory movement transactions		 |
| FactInventorySnapshot | Daily inventory balances			 |
| FactProduction 	| Manufacturing production orders and output |

---

# Grain Definition

| Fact Table 		| Grain (One Row Represents)	 		|
|------------		|----------------------------			|
| FactPurchase 		| One Purchase Order Line received 		|
| FactSales 		| One Sales Order Line 				|
| FactInventoryMovement | One Inventory Movement Transaction 		|
| FactInventorySnapshot | One Product–Warehouse combination per Day 	|
| FactProduction	| One Production Order 				|

---

# Measures

| Fact Table            | Key Measures 											       |
|-----------------------|------------------------------------------------------------------------------------------------------|
| FactPurchase          | Ordered Quantity, Received Quantity, Rejected Quantity, Unit Cost, Purchase Amount 		       |
| FactSales 		| Ordered Quantity, Shipped Quantity, Unit Price, Sales Amount, Discount Amount, Profit 	       |
| FactInventoryMovement | Movement Quantity, Movement Value 							 	       |
| FactInventorySnapshot | Opening Quantity, Closing Quantity, Available Quantity, Reserved Quantity 			       |
| FactProduction	| Planned Quantity, Produced Quantity, Rejected Quantity, Production Cost, Machine Hours, Labour Hours |


# Enterprise Star Schema

> **Diagram to be added in the next module.**

The warehouse uses a Star Schema where multiple fact tables share common conformed dimensions.

Shared dimensions include:

- DimDate
- DimProduct
- DimWarehouse

These conformed dimensions enable consistent reporting across Purchasing, Inventory, Production, and Sales.

---

# Design Decisions

## 1. Star Schema

A Star Schema has been selected for the data warehouse due to its simplicity, scalability, and optimized query performance for analytical workloads.

---

## 2. Conformed Dimensions

Dimensions such as Product, Date, and Warehouse are shared across multiple fact tables to ensure consistency in reporting and simplify analytical queries.

---

## 3. Inventory Modeling

Inventory is modeled using two complementary fact tables:

### FactInventoryMovement

Stores every inventory transaction including:

- Material Receipts
- Goods Issues
- Warehouse Transfers
- Inventory Adjustments

This supports detailed transaction-level analysis and inventory traceability.

### FactInventorySnapshot

Stores daily inventory balances for each Product and Warehouse combination.

This enables:

- Stock-on-hand reporting
- Historical inventory trend analysis
- Inventory aging
- Fast dashboard performance

Using both transaction and snapshot facts follows enterprise data warehouse best practices.

---

## 4. Surrogate Keys

All dimension tables will use integer-based surrogate keys rather than business keys.

Benefits include:

- Improved query performance
- Stable primary keys
- Simplified handling of business key changes
- Better support for Slowly Changing Dimensions

---

## 5. Slowly Changing Dimensions (SCD)

The warehouse is designed to support Slowly Changing Dimension (SCD) Type 2 for dimensions where historical tracking is required, such as Supplier or Customer.

SCD Type 2 preserves historical records by inserting new dimension rows whenever tracked attributes change, ensuring historical reports remain accurate.

---

# Future Enhancements

Potential enhancements for future project iterations include:

- Currency Dimension for multi-currency reporting
- Geographic Dimension
- Product Hierarchies
- Fiscal Calendar support
- Role-playing Date Dimensions
- Incremental ETL processes
- Data Quality and Audit Tables

---

# Summary

This Logical Data Model establishes a scalable enterprise foundation for the SupplyChainDB-Pro data warehouse. The use of conformed dimensions, well-defined fact table grains, surrogate keys, and Star Schema design aligns with industry-standard dimensional modeling practices and supports efficient reporting and analytics using SQL Server and Power BI.