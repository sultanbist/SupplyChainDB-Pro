# Customer ETL Design

## Objective

Load customer master data from the generated CSV file into the SQL Server
dim.DimCustomer table.

This ETL process supports the initial customer master load and establishes a
reusable pattern for future master data ETL processes.

---

# Source

File

Data/Customers.csv

Format

CSV

---

# Target

Table

dim.DimCustomer

---

# ETL Process

1. Verify the source CSV file exists.
2. Read the CSV using Pandas.
3. Validate mandatory columns.
4. Establish a connection to SQL Server.
5. Delete existing records from dim.DimCustomer.
6. Reset the identity seed.
7. Load customer records into SQL Server.
8. Commit the transaction.
9. Display execution summary.

---

# Mandatory Columns

- CustomerCode
- CustomerName
- CustomerType
- Industry
- Country
- State
- City
- SalesRegion
- PaymentTerms
- CreditLimit
- Status
- CreatedDate
- ModifiedDate

---

# Error Handling

The ETL process should:

- Validate source file availability.
- Handle SQL Server connection errors.
- Roll back transactions automatically if an error occurs.
- Display meaningful error messages.

---

# Execution Summary

Display:

- Start Time
- End Time
- Rows Read
- Rows Loaded
- Total Execution Time

---

# Future Enhancements

- Incremental Loading
- Duplicate Detection
- ETL Audit Logging
- Data Quality Validation
- Email Notifications