# Supplier ETL Design

## Objective

Load supplier master data from the generated CSV file into the SQL Server
DimSupplier table.

This ETL process supports the initial master data load and can also be reused
for future refreshes.

---

# Source

File

Data/Suppliers.csv

Format

CSV

---

# Target

Table

dbo.DimSupplier

---

# ETL Steps

1. Read Suppliers.csv using Pandas.
2. Validate the source file exists.
3. Validate mandatory columns.
4. Connect to SQL Server using the shared database connection.
5. Truncate DimSupplier (Initial Load).
6. Insert all supplier records.
7. Commit the transaction.
8. Display execution summary.

---

# Data Validation

Mandatory Columns

- SupplierCode
- SupplierName
- SupplierCategory
- Country
- State
- City
- PaymentTerms
- LeadTimeDays
- Rating
- Status
- CreatedDate
- ModifiedDate

---

# Error Handling

The ETL should:

- Catch file errors.
- Catch database connection errors.
- Rollback failed transactions.
- Display meaningful error messages.

---

# Logging

Display

- Start Time
- End Time
- Rows Read
- Rows Loaded
- Execution Time

---

# Future Enhancements

Later versions may include:

- Logging table (ETL_Log)
- Incremental Loads
- Duplicate Detection
- Data Quality Rules
- Email Notifications
- Retry Mechanism