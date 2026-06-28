# SupplyChainDB-Pro

# Business Requirements Document (BRD)

**Project Name:** SupplyChainDB-Pro

**Version:** 1.0

**Prepared By:** Sultan Singh

**Project Type:** End-to-End Supply Chain Analytics Portfolio Project

---

# 1. Executive Summary

SupplyChainDB-Pro is a professional end-to-end Supply Chain Analytics project designed to demonstrate practical analytics skills using SQL Server, Power BI, Python, and GitHub.

The project simulates a manufacturing company's supply chain operations and develops an enterprise-style analytical data warehouse capable of supporting inventory management, procurement analysis, warehouse operations, sales reporting, and logistics performance monitoring.

The solution is designed using industry best practices in dimensional modeling and business intelligence.

---

# 2. Business Objective

The primary objective of this project is to provide management with accurate, timely, and actionable insights into supply chain performance.

The analytics platform should enable decision-makers to:

* Optimize inventory levels
* Improve supplier performance
* Monitor warehouse efficiency
* Analyze sales performance
* Improve logistics operations
* Support data-driven business decisions

---

# 3. Company Overview

**Company Name:** Apex Manufacturing Pvt. Ltd.

**Industry:** Industrial Equipment Manufacturing

**Business Model:** Make-to-Stock (MTS)

### Products

* Electric Motors
* Industrial Pumps
* Gearboxes
* Control Panels
* Spare Parts

The company manufactures industrial equipment using purchased raw materials and components before distributing finished goods to customers.

---

# 4. Supply Chain Process

Supplier

↓

Purchase Order

↓

Goods Receipt

↓

Warehouse Storage

↓

Inventory Management

↓

Customer Orders

↓

Shipment

↓

Customer Delivery

---

# 5. Business Departments

| Department           | Responsibility                              |
| -------------------- | ------------------------------------------- |
| Procurement          | Purchase raw materials and manage suppliers |
| Warehouse            | Receive, store and issue inventory          |
| Inventory Control    | Monitor stock levels and replenishment      |
| Sales                | Process customer orders                     |
| Logistics            | Deliver products to customers               |
| Executive Management | Monitor overall business performance        |

---

# 6. Project Scope

## Included

* Procurement Analytics
* Inventory Analytics
* Warehouse Analytics
* Sales Analytics
* Logistics Analytics
* Executive KPI Dashboard
* SQL Server Data Warehouse
* Power BI Dashboards
* Python Forecasting
* GitHub Documentation

## Excluded

* Production Planning
* Bills of Materials (BOM)
* Manufacturing Routing
* Finance
* HR
* Quality Management

---

# 7. Business KPIs

# SupplyChainDB-Pro - Key Performance Indicators (KPIs)

| Business Area       | KPI                           | Description                                        | Formula                                     | Business Value                  |
| ------------------- | ----------------------------- | -------------------------------------------------- | ------------------------------------------- | ------------------------------- |
| Procurement         | Purchase Spend                | Total value of purchase orders                     | SUM(Purchase Amount)                        | Monitor procurement expenditure |
| Procurement         | Average Purchase Lead Time    | Average days between PO creation and receipt       | Receipt Date - PO Date                      | Measure supplier responsiveness |
| Procurement         | Supplier On-Time Delivery %   | Deliveries received on or before promised date     | On-Time Deliveries ÷ Total Deliveries × 100 | Evaluate supplier reliability   |
| Procurement         | Supplier Fill Rate %          | Percentage of ordered quantity received            | Received Qty ÷ Ordered Qty × 100            | Measure supplier fulfillment    |
| Procurement         | Purchase Order Cycle Time     | Average time from PO creation to closure           | Close Date - PO Date                        | Improve procurement efficiency  |
| Procurement         | Supplier Spend by Vendor      | Purchase spend by supplier                         | SUM(Purchase Amount) by Supplier            | Supplier performance analysis   |
| Inventory           | Current Inventory Quantity    | Current stock available                            | SUM(On Hand Quantity)                       | Daily inventory visibility      |
| Inventory           | Current Inventory Value       | Monetary value of inventory                        | Quantity × Unit Cost                        | Working capital monitoring      |
| Inventory           | Inventory Turnover            | Number of times inventory is sold/consumed         | COGS ÷ Average Inventory                    | Inventory efficiency            |
| Inventory           | Days of Inventory (DOI)       | Average days inventory remains in stock            | Average Inventory ÷ Daily COGS              | Stock optimization              |
| Inventory           | Stockout Rate                 | Percentage of stockout events                      | Stockouts ÷ Total Products × 100            | Service level measurement       |
| Inventory           | Reorder Compliance            | Products below reorder point                       | Products Below Reorder Level                | Replenishment monitoring        |
| Inventory           | ABC Classification            | Categorization by inventory value                  | ABC Analysis                                | Inventory prioritization        |
| Inventory           | Slow Moving Inventory         | Inventory with little or no movement               | Business Rule                               | Reduce excess stock             |
| Inventory           | Dead Stock                    | Inventory with no movement for defined period      | Business Rule                               | Free warehouse space            |
| Warehouse           | Warehouse Utilization %       | Storage capacity utilization                       | Used Capacity ÷ Total Capacity × 100        | Space optimization              |
| Warehouse           | Inventory by Warehouse        | Quantity/value stored per warehouse                | SUM(Inventory) by Warehouse                 | Warehouse planning              |
| Warehouse           | Goods Receipt Volume          | Quantity received during a period                  | SUM(Received Quantity)                      | Receiving workload              |
| Warehouse           | Inventory Accuracy            | System quantity vs physical count                  | Matching Records ÷ Total Records × 100      | Inventory control               |
| Warehouse           | Stock Movement Volume         | Total inventory movements                          | Count of Movements                          | Warehouse activity analysis     |
| Sales               | Sales Revenue                 | Total sales value                                  | SUM(Sales Amount)                           | Revenue tracking                |
| Sales               | Units Sold                    | Total quantity sold                                | SUM(Sales Quantity)                         | Demand analysis                 |
| Sales               | Average Order Value           | Revenue per customer order                         | Revenue ÷ Number of Orders                  | Sales performance               |
| Sales               | Top Selling Products          | Products ranked by sales                           | Revenue by Product                          | Product performance             |
| Sales               | Customer Revenue Contribution | Revenue by customer                                | SUM(Sales Amount) by Customer               | Customer segmentation           |
| Sales               | Monthly Sales Growth %        | Month-over-month sales increase                    | Growth Formula                              | Trend analysis                  |
| Logistics           | Shipment Count                | Total shipments dispatched                         | COUNT(Shipment ID)                          | Logistics workload              |
| Logistics           | On-Time Shipment %            | Shipments delivered on or before promised date     | On-Time Shipments ÷ Total Shipments × 100   | Delivery performance            |
| Logistics           | Average Transit Time          | Average delivery duration                          | Delivery Date - Shipment Date               | Transportation efficiency       |
| Logistics           | Late Shipment Count           | Number of delayed shipments                        | COUNT(Late Shipments)                       | Service improvement             |
| Logistics           | Regional Delivery Performance | On-time delivery by region                         | On-Time % by Region                         | Regional logistics analysis     |
| Executive Dashboard | Total Revenue                 | Overall company revenue                            | SUM(Sales Amount)                           | Executive reporting             |
| Executive Dashboard | Total Purchase Spend          | Overall procurement spend                          | SUM(Purchase Amount)                        | Cost monitoring                 |
| Executive Dashboard | Inventory Value               | Total inventory investment                         | SUM(Inventory Value)                        | Working capital                 |
| Executive Dashboard | Inventory Turnover            | Overall inventory efficiency                       | COGS ÷ Average Inventory                    | Supply chain performance        |
| Executive Dashboard | Supplier Performance Score    | Composite supplier KPI                             | Weighted KPI Score                          | Supplier ranking                |
| Executive Dashboard | Customer Service Level        | Percentage of orders fulfilled on time             | On-Time Orders ÷ Total Orders × 100         | Customer satisfaction           |
| Executive Dashboard | Perfect Order Rate            | Orders delivered complete, on time and damage-free | Perfect Orders ÷ Total Orders × 100         | Overall supply chain excellence |

# 8. Business Questions

1. Procurement

Questions the business asks:

Which suppliers deliver late?
Which supplier has the highest spend?
What is the average purchase lead time?
Which suppliers have poor quality or incomplete deliveries?

Example KPIs:

Supplier On-Time Delivery %
Average Lead Time
Purchase Spend
Fill Rate

2. Inventory Management

Questions include:

Which products are overstocked?
Which products are at risk of stockout?
What is inventory turnover?
How many days of inventory do we have?

Example KPIs:

Inventory Turnover
Days of Inventory
Stockout Rate
Inventory Value
ABC Classification

3. Warehouse Operations

Questions include:

Which warehouse stores the most inventory?
How much stock is received each month?
Which warehouse has the highest utilization?

Example KPIs:

Inventory by Warehouse
Receiving Volume
Warehouse Utilization

4. Sales

Questions include:

Which products sell the most?
Which customers generate the highest revenue?
Monthly sales trends
Product profitability (future enhancement)

Example KPIs:

Revenue
Units Sold
Average Order Value
Sales Growth

5. Logistics

Questions include:

Which shipments are delayed?
Average delivery time
On-time delivery %
Shipment volume

Example KPIs:

On-Time Delivery
Transit Time
Shipment Count

# 9. Assumptions

* Single manufacturing company
* Four warehouses
* Multiple suppliers
* Multiple customers
* Historical transactional data available
* Daily inventory snapshots maintained
* Inventory movement transactions recorded

---

# 10. Success Criteria

The project will be considered successful if it:

* Produces an enterprise-quality SQL Server database
* Implements a star schema
* Supports business KPIs
* Includes professional Power BI dashboards
* Demonstrates Python analytics
* Is fully documented
* Is published on GitHub with version control
