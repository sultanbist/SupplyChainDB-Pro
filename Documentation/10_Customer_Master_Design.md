# Customer Master Design

## Objective

The Customer Master stores all business customers purchasing products from Apex Manufacturing Pvt. Ltd.

This dimension supports Sales Analytics, Customer Segmentation, Revenue Analysis, OTIF Reporting, and Regional Sales Dashboards.

---

# Business Rules

- Every customer has a unique CustomerCode.
- Every customer belongs to one CustomerType.
- Every customer belongs to one Industry.
- Every customer belongs to one SalesRegion.
- Every customer has one PaymentTerm.
- Customer Status can be Active or Inactive.

---

# Table Structure

| Column | Description |
|----------|-------------|
| CustomerKey | Surrogate Key |
| CustomerCode | Business Key |
| CustomerName | Company Name |
| CustomerType | OEM, Distributor, Dealer, Export, EPC |
| Industry | Automotive, Mining, Cement, Steel, Power, Construction |
| Country | Customer Country |
| State | State |
| City | City |
| SalesRegion | North, South, East, West, Central, Export |
| PaymentTerms | Advance, Net 30, Net 45, Net 60 |
| CreditLimit | Approved Credit Limit |
| Status | Active / Inactive |
| CreatedDate | Record Created |
| ModifiedDate | Record Modified |

---

# Customer Types

- OEM
- Distributor
- Dealer
- EPC
- Export

---

# Industries

- Automotive
- Steel
- Mining
- Cement
- Construction
- Power
- Manufacturing

---

# Sales Regions

- North
- South
- East
- West
- Central
- Export

---

# Record Volume

Initial Load

150 Customers

Future

5000+

---

# Naming Convention

CUS0001

CUS0002

CUS0003

---

# Output

Data/Customers.csv