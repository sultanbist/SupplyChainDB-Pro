# 17_Employee_Master_Design.md

# Employee Master Design

**Project:** SupplyChainDB-Pro
**Module:** Employee Master
**Schema:** `dim`
**Table:** `DimEmployee`

---

# 1. Objective

The Employee Dimension stores employee master information used across transactional fact tables.

In the current project, employees are primarily associated with Purchase transactions. The dimension has been designed so it can also support future Sales, Inventory, Logistics, and Operations fact tables without structural changes.

This is a Type 1 Slowly Changing Dimension (SCD Type 1), where updates overwrite existing attribute values.

---

# 2. Business Purpose

The Employee Dimension enables analysis such as:

* Purchases handled by employee
* Purchase volume by buyer
* Department-wise procurement activity
* Operational performance
* Future employee productivity KPIs
* Cross-functional reporting

---

# 3. Source

Employee records are generated using the project data generator.

```
Employees.csv
```

The file is created by:

```
13_generate_employees.py
```

---

# 4. Target Table

```
dim.DimEmployee
```

---

# 5. Table Structure

| Column       | Data Type | Description                    |
| ------------ | --------- | ------------------------------ |
| EmployeeKey  | int       | Surrogate Primary Key          |
| EmployeeCode | varchar   | Business Employee Code         |
| EmployeeName | varchar   | Employee Full Name             |
| Department   | varchar   | Business Department            |
| Designation  | varchar   | Employee Designation           |
| CreatedDate  | datetime2 | Record Creation Timestamp      |
| ModifiedDate | datetime2 | Record Last Modified Timestamp |

---

# 6. Business Keys

Natural Key

```
EmployeeCode
```

Primary Key

```
EmployeeKey
```

---

# 7. Departments

The project uses a small but representative set of business departments.

* Procurement
* Warehouse
* Sales
* Finance
* Logistics
* Quality
* Operations

These departments provide sufficient coverage for Supply Chain Analytics while keeping the portfolio project simple.

---

# 8. Employee Designations

Example designations include:

* Purchase Manager
* Buyer
* Warehouse Manager
* Inventory Executive
* Sales Executive
* Regional Sales Manager
* Finance Executive
* Logistics Coordinator
* Quality Inspector
* Operations Manager

The design can easily be extended with additional designations in future.

---

# 9. Sample Data

| EmployeeCode | EmployeeName   | Department  | Designation            |
| ------------ | -------------- | ----------- | ---------------------- |
| EMP001       | Amit Sharma    | Procurement | Purchase Manager       |
| EMP002       | Neha Verma     | Procurement | Buyer                  |
| EMP003       | Rahul Mehta    | Warehouse   | Warehouse Manager      |
| EMP004       | Priya Singh    | Warehouse   | Inventory Executive    |
| EMP005       | Vikram Patel   | Sales       | Sales Executive        |
| EMP006       | Sneha Joshi    | Sales       | Regional Sales Manager |
| EMP007       | Arjun Nair     | Finance     | Finance Executive      |
| EMP008       | Karan Gupta    | Logistics   | Logistics Coordinator  |
| EMP009       | Pooja Kulkarni | Quality     | Quality Inspector      |
| EMP010       | Rohit Desai    | Operations  | Operations Manager     |

---

# 10. Data Quality Rules

The ETL validates the following:

* EmployeeCode must be unique.
* EmployeeName cannot be blank.
* Department cannot be blank.
* Designation cannot be blank.
* Duplicate EmployeeCodes are removed before loading.
* CreatedDate is populated during the ETL load.
* ModifiedDate is populated during the ETL load.

---

# 11. ETL Flow

```
Generate Employee Master
        ↓
Employees.csv
        ↓
Load Employee Master
        ↓
dim.DimEmployee
```

---

# 12. Dependencies

The Employee Dimension should be loaded before any fact tables that reference employees.

Current dependency:

```
DimEmployee
        ↓
FactPurchase
```

Future fact tables may also reference this dimension, including Sales, Inventory Movements, Logistics, and Operations.

---

# 13. Design Principles

This module follows the overall project principles:

* Enterprise-ready but simple.
* Minimize unnecessary complexity.
* Use surrogate keys for dimensional modeling.
* Preserve referential integrity through foreign keys.
* Maintain consistent ETL architecture across all master dimensions.

---

# 14. Future Enhancements

Potential enhancements include:

* Manager hierarchy
* Employee location
* Employment status
* Email address
* Cost center
* Joining date
* Separation date
* SCD Type 2 implementation
* Role-based security integration

These enhancements are intentionally deferred to keep the current portfolio project focused and maintainable.
