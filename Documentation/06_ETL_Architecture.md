# \# 06 - ETL Architecture

# 

# \## Objective

# 

# Design and implement a reusable, modular ETL (Extract, Transform, Load) framework to populate the SupplyChainDW data warehouse from Python-generated datasets.

# 

# \---

# 

# \# ETL Architecture Overview

# 

# The project follows a modular ETL architecture where each dataset is generated using Python and loaded into SQL Server through a reusable database connection module.

# 

# ```text

# &#x20;                Source Data Generation

# &#x20;                        │

# &#x20;                        ▼

# &#x20;             Python ETL Scripts (Pandas)

# &#x20;                        │

# &#x20;                        ▼

# &#x20;             Data Validation \& Cleaning

# &#x20;                        │

# &#x20;                        ▼

# &#x20;        SQLAlchemy + pyodbc Database Engine

# &#x20;                        │

# &#x20;                        ▼

# &#x20;         SQL Server Data Warehouse (SupplyChainDW)

# &#x20;                        │

# &#x20;                        ▼

# &#x20;            SQL Analytics \& Power BI Reports

# ```

# 

# \---

# 

# \# ETL Components

# 

# \## 1. Data Generation

# 

# Python scripts generate realistic manufacturing data for:

# 

# \* Date Dimension

# \* Products

# \* Suppliers

# \* Customers

# \* Warehouses

# \* Employees

# \* Purchase Orders

# \* Inventory Movements

# \* Inventory Snapshots

# \* Production Orders

# \* Sales Orders

# 

# Each dataset is created independently to keep the ETL process modular and maintainable.

# 

# \---

# 

# \## 2. Data Validation

# 

# Before loading data into SQL Server, each dataset is validated for:

# 

# \* Null values

# \* Duplicate records

# \* Invalid data types

# \* Primary key uniqueness

# \* Foreign key consistency

# \* Business rule compliance

# 

# Validation reduces the risk of loading incorrect or inconsistent data.

# 

# \---

# 

# \## 3. Database Connectivity

# 

# A reusable connection module (`db\_connection.py`) centralizes all SQL Server connectivity.

# 

# Configuration includes:

# 

# \* SQL Server: localhost

# \* Database: SupplyChainDW

# \* Windows Authentication

# \* ODBC Driver 18 for SQL Server

# \* SQLAlchemy Engine

# 

# This design avoids duplicate connection logic across ETL scripts.

# 

# \---

# 

# \## 4. Data Loading

# 

# The ETL scripts load validated datasets into SQL Server using SQLAlchemy.

# 

# Typical loading sequence:

# 

# 1\. Dimension Tables

# 2\. Lookup Tables

# 3\. Fact Tables

# 

# Loading dimensions first ensures that all foreign key relationships are available before transactional data is inserted.

# 

# \---

# 

# \## 5. Data Validation After Load

# 

# Each ETL process performs post-load validation by checking:

# 

# \* Number of inserted rows

# \* Table row counts

# \* Duplicate key detection

# \* Referential integrity

# \* Sample data verification

# 

# These checks confirm that data has been successfully loaded.

# 

# \---

# 

# \# ETL Folder Structure

# 

# ```text

# Python/

# │

# ├── db\_connection.py

# ├── test\_connection.py

# ├── 01\_generate\_dim\_date.py

# ├── 02\_generate\_products.py

# ├── 03\_generate\_suppliers.py

# ├── 04\_generate\_customers.py

# ├── 05\_generate\_warehouses.py

# ├── 06\_generate\_employees.py

# ├── 07\_generate\_purchase\_orders.py

# ├── 08\_generate\_inventory.py

# ├── 09\_generate\_production.py

# ├── 10\_generate\_sales.py

# └── utils.py

# ```

# 

# \---

# 

# \# ETL Design Principles

# 

# The ETL framework is designed around the following principles:

# 

# \* Modular scripts with a single responsibility.

# \* Reusable database connection logic.

# \* Consistent naming conventions.

# \* Validation before and after data loading.

# \* Clear separation between SQL, Python, Power BI, and documentation.

# \* Version-controlled codebase using Git.

# 

# \---

# 

# \# Future Enhancements

# 

# The architecture has been designed to support future improvements such as:

# 

# \* Incremental data loading

# \* Logging and audit tables

# \* Error handling and retry mechanisms

# \* Configuration files for environment variables

# \* Automated scheduling using Windows Task Scheduler or SQL Server Agent

# \* Cloud deployment and CI/CD integration

# 

# \---

# 

# \# Deliverables Completed

# 

# \* ETL architecture designed.

# \* Reusable database connection module created.

# \* Python environment configured.

# \* Date dimension generation automated.

# \* SQL Server connectivity established.

# 

# \---

# 

# \# Next Module

# 

# Build the first end-to-end ETL pipeline by loading the generated Date Dimension into SQL Server and validating the results. This pattern will then be reused for all remaining dimensions and fact tables.



