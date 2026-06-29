# 07 - Product Master Design

## Objective

Design the Product Master for **Apex Manufacturing Pvt. Ltd.** by defining product categories, coding standards, business attributes, and product hierarchy. This document serves as the foundation for the Product Dimension (`dim.DimProduct`) in the enterprise data warehouse.

---

# Company Overview

**Company Name:** Apex Manufacturing Pvt. Ltd.

**Industry:** Industrial Equipment Manufacturing

**Business Model:** Make-to-Stock (MTS)

Apex Manufacturing produces industrial equipment for manufacturing, automation, material handling, and hydraulic applications. Products are manufactured based on forecasted demand and stocked in warehouses before customer dispatch.

---

# Product Hierarchy

The product master is organized into four business categories.

| Category         | Prefix | Description                                                   |
| ---------------- | ------ | ------------------------------------------------------------- |
| Raw Material     | RM     | Purchased materials consumed during production                |
| Component        | CP     | Purchased components assembled into finished products         |
| Work-in-Progress | WIP    | Semi-finished products used in intermediate production stages |
| Finished Goods   | FG     | Final products manufactured and sold to customers             |

---

# Product Coding Standard

Each product is assigned a unique business code using the following format:

```text
<Category Prefix>-<4 Digit Number>
```

Examples:

```text
RM-0001
CP-0001
WIP-0001
FG-0001
```

This coding standard provides consistency across procurement, production, inventory, and sales processes.

---

# Product Attributes

Each product record contains the following business attributes.

| Attribute     | Description                              |
| ------------- | ---------------------------------------- |
| ProductKey    | Surrogate key used in the data warehouse |
| ProductCode   | Unique business identifier               |
| ProductName   | Product description                      |
| Category      | Product classification                   |
| UnitOfMeasure | Inventory unit (Nos, Kg, Litres, Metres) |
| StandardCost  | Standard manufacturing or purchase cost  |
| StandardPrice | Selling price (Finished Goods only)      |
| IsActive      | Indicates whether the product is active  |

---

# Product Categories

## Raw Materials (RM)

These materials are purchased from suppliers and consumed during manufacturing.

| Product Code | Product Name        |
| ------------ | ------------------- |
| RM-0001      | Mild Steel Sheet    |
| RM-0002      | Stainless Steel Rod |
| RM-0003      | Aluminium Casting   |
| RM-0004      | Copper Wire         |
| RM-0005      | Rubber Seal         |
| RM-0006      | Ball Bearing        |
| RM-0007      | Industrial Paint    |
| RM-0008      | Steel Fasteners     |
| RM-0009      | Hydraulic Hose      |
| RM-0010      | Lubricating Oil     |

---

## Components (CP)

Purchased components assembled into finished products.

| Product Code | Product Name    |
| ------------ | --------------- |
| CP-0001      | Electric Motor  |
| CP-0002      | PLC Controller  |
| CP-0003      | Pressure Sensor |
| CP-0004      | Solenoid Valve  |
| CP-0005      | Control Relay   |

---

## Work-in-Progress (WIP)

Semi-finished assemblies created during production.

| Product Code | Product Name             |
| ------------ | ------------------------ |
| WIP-0001     | Pump Housing Assembly    |
| WIP-0002     | Gearbox Sub-Assembly     |
| WIP-0003     | Valve Body Assembly      |
| WIP-0004     | Motor Mount Assembly     |
| WIP-0005     | Control Panel Wiring Kit |

---

## Finished Goods (FG)

Products manufactured and sold to customers.

| Product Code | Product Name           |
| ------------ | ---------------------- |
| FG-0001      | Hydraulic Pump         |
| FG-0002      | Industrial Valve       |
| FG-0003      | Gearbox Assembly       |
| FG-0004      | Conveyor Roller        |
| FG-0005      | Hydraulic Cylinder     |
| FG-0006      | Air Compressor         |
| FG-0007      | Electric Actuator      |
| FG-0008      | Control Panel          |
| FG-0009      | Industrial Fan         |
| FG-0010      | Material Handling Unit |

---

# Unit of Measure Standards

| Unit   | Description      |
| ------ | ---------------- |
| Nos    | Individual items |
| Kg     | Kilograms        |
| Litres | Liquid materials |
| Metres | Linear materials |

---

# Business Assumptions

* The company follows a **Make-to-Stock (MTS)** production strategy.
* Raw materials and components are procured from approved suppliers.
* Finished goods are manufactured internally and stored in warehouses before dispatch.
* Every product belongs to exactly one category.
* Product codes are unique across the organization.
* Inactive products are retained for historical reporting and audit purposes.

---

# Data Warehouse Design Considerations

The Product Dimension (`dim.DimProduct`) will:

* Use a surrogate key (`ProductKey`) as the primary key.
* Store the business product code separately (`ProductCode`).
* Support inventory, procurement, production, and sales analytics.
* Serve as a conformed dimension shared across all fact tables.

---

# Sample Analytics

The Product Dimension enables analysis such as:

* Inventory value by product category.
* Procurement spend by raw material.
* Production output by finished product.
* Sales revenue by product.
* Product profitability.
* Warehouse stock distribution.
* Inventory ageing.
* Product movement trends.

---

# Deliverables Completed

* Product hierarchy defined.
* Product coding standards established.
* Product attributes documented.
* Product categories finalized.
* Business assumptions documented.
* Sample product catalogue prepared.

---

# Next Module

Develop **`02_generate_products.py`** to generate realistic Product Master data, export it to CSV, load it into `dim.DimProduct`, and validate the results using the reusable ETL framework.
