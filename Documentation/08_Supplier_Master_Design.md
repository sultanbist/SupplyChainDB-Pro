# Supplier Master Design

## Objective

The Supplier Master stores all approved vendors supplying raw materials,
components, packaging material and indirect procurement items.

This table is a Slowly Changing Dimension (Type 1).

Supplier information is used by

- Purchase Orders
- Goods Receipts
- Vendor Performance
- OTIF Analysis
- Lead Time Analysis
- Procurement Dashboard

---

# Business Rules

- Every supplier has a unique SupplierCode.
- Supplier Name should be unique.
- Each supplier belongs to one Country.
- Each supplier belongs to one State.
- Every supplier supplies one or more Categories.
- Supplier Status can be:
    - Active
    - Inactive

---

# Table Structure

| Column | Data Type | Description |
|---------|-----------|-------------|
| SupplierKey | INT Identity | Surrogate Key |
| SupplierCode | VARCHAR(20) | Business Key |
| SupplierName | VARCHAR(100) | Supplier Name |
| SupplierCategory | VARCHAR(50) | Raw Material, Packaging, Components etc. |
| Country | VARCHAR(50) | Country |
| State | VARCHAR(50) | State |
| City | VARCHAR(50) | City |
| PaymentTerms | VARCHAR(30) | Payment Terms |
| LeadTimeDays | INT | Standard Lead Time |
| Rating | DECIMAL(3,1) | Supplier Rating |
| Status | VARCHAR(20) | Active / Inactive |
| CreatedDate | DATE | Record Created |
| ModifiedDate | DATE | Last Modified |

---

# Supplier Categories

Examples

- Steel
- Electronics
- Packaging
- Fasteners
- Bearings
- Rubber
- Chemicals
- Paint
- Castings
- Logistics

---

# Payment Terms

Typical values

- Advance
- Net 15
- Net 30
- Net 45
- Net 60

---

# Lead Time

Lead time varies according to supplier capability.

Typical Range

5–45 Days

---

# Supplier Rating

Rating Scale

1.0–5.0

Example

4.8

---

# Status Distribution

Approximately

95% Active

5% Inactive

---

# Record Volume

Initial Load

100 Suppliers

Future

1000+

---

# Naming Convention

SupplierCode

SUP0001
SUP0002
SUP0003

---

# Data Generation Logic

Python will generate

- SupplierCode
- SupplierName
- Category
- Address
- Payment Terms
- Lead Time
- Rating
- Status

Output

Data/Suppliers.csv

---

# Future Enhancements

Later sprints may include

- Supplier Contacts
- Multiple Plant Support
- Vendor Scorecards
- Preferred Supplier Flag
- ESG Rating
- Incoterms
- Currency
- GST Number