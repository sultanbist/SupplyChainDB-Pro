# 05 - Python ETL Setup

## Objective

Set up a professional Python development environment to support data generation, ETL automation, and SQL Server integration for the **SupplyChainDB-Pro** project.

---

# Technology Stack

| Component       | Version / Tool                             |
| --------------- | ------------------------------------------ |
| Python          | Python 3.x                                 |
| IDE             | Visual Studio Code                         |
| Database        | SQL Server Developer Edition               |
| Database Client | SQL Server Management Studio (SSMS 22.7.2) |
| Version Control | Git & GitHub                               |

---

# Python Environment Setup

A dedicated Python virtual environment was created to isolate project dependencies.

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

**Command Prompt**

```cmd
.venv\Scripts\activate.bat
```

**PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

---

# Installed Python Packages

The following packages were installed for the project.

| Package    | Purpose                               |
| ---------- | ------------------------------------- |
| pandas     | Data generation and manipulation      |
| faker      | Generate realistic sample master data |
| openpyxl   | Excel file support                    |
| pyodbc     | SQL Server connectivity               |
| SQLAlchemy | Database engine and ETL framework     |

Installation command:

```bash
pip install pandas faker openpyxl pyodbc sqlalchemy
```

---

# Project Folder Structure

```
SupplyChainDB-Pro/
│
├── Documentation/
├── SQL/
├── Python/
│   ├── db_connection.py
│   ├── test_connection.py
│   ├── 01_generate_dim_date.py
│   └── ...
│
├── Data/
├── PowerBI/
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Reusable Database Connection Module

A reusable Python module (`db_connection.py`) was created to centralize SQL Server connectivity.

Benefits include:

* Single location for database configuration
* Reusable across all ETL scripts
* Easier maintenance
* Reduced code duplication

---

# SQL Server Configuration

| Setting        | Value                         |
| -------------- | ----------------------------- |
| Server         | localhost                     |
| Database       | SupplyChainDW                 |
| Authentication | Windows Authentication        |
| Driver         | ODBC Driver 18 for SQL Server |

---

# Development Workflow

The project follows the workflow below:

```
Python Script
      ↓
Generate Data
      ↓
(Optional) Export CSV
      ↓
Load into SQL Server
      ↓
Validate Data
      ↓
Power BI Reporting
```

---

# Best Practices Adopted

* Python virtual environment for dependency isolation.
* Reusable database connection module.
* Modular Python scripts for each ETL process.
* Git version control after each completed module.
* Professional project folder structure.
* Clear separation between SQL, Python, documentation, and Power BI assets.

---

# Deliverables Completed

* Python installed and configured.
* Virtual environment created.
* Required libraries installed.
* VS Code configured for Python development.
* SQL Server connectivity prepared.
* `DimDate.csv` successfully generated (1,827 rows).
* Reusable database connection module initiated.

---

# Next Module

The next module will focus on building the automated ETL pipeline to load generated data into SQL Server and validate the results.
