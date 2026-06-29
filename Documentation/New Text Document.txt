## 1. Database architecture

ERP / CRM / Excel Files
          │
          ▼
      Staging Layer
          │
          ▼
    Data Warehouse
          │
          ▼
      Power BI

## 2. Database name
SupplyChainDW
The suffix DW clearly indicates a Data Warehouse.

## 3. Schemas
SupplyChainDW
│
├── dbo
├── dim
├── fact
├── staging
├── audit
└── reporting

## 4.Naming conventions

| Object          | Naming Standard   | Example       |
| --------------- | ----------------- | ------------- |
| Database        | PascalCase        | SupplyChainDW |
| Schema          | lowercase         | dim           |
| Dimension Table | Dim               | DimProduct    |
| Fact Table      | Fact              | FactSales     |
| Primary Key     | `<TableName>Key`  | ProductKey    |
| Business Key    | Code/ID           | ProductCode   |
| Foreign Key     | Same as parent PK | ProductKey    |


## 5. Dimension tables

dim.DimDate
| Column      | Data Type   | Notes                         |
| ----------- | ----------- | ----------------------------- |
| DateKey     | INT         | Primary Key (YYYYMMDD format) |
| FullDate    | DATE        | Calendar date                 |
| Day         | TINYINT     | Day of month                  |
| Month       | TINYINT     | Month number                  |
| MonthName   | VARCHAR(20) | January, February...          |
| Quarter     | TINYINT     | 1–4                           |
| Year        | SMALLINT    | Calendar year                 |
| WeekdayName | VARCHAR(20) | Monday, Tuesday...            |
| IsWeekend   | BIT         | 0 = No, 1 = Yes               |

dim.DimProduct
| Column        | Data Type     |
| ------------- | ------------- |
| ProductKey    | INT IDENTITY  |
| ProductCode   | VARCHAR(20)   |
| ProductName   | VARCHAR(100)  |
| Category      | VARCHAR(50)   |
| SubCategory   | VARCHAR(50)   |
| Brand         | VARCHAR(50)   |
| UnitOfMeasure | VARCHAR(20)   |
| StandardCost  | DECIMAL(18,2) |
| LaunchDate    | DATE          |
| Status        | VARCHAR(20)   |

dim.DimSupplier
| Column       | Data Type    |
| ------------ | ------------ |
| SupplierKey  | INT IDENTITY |
| SupplierCode | VARCHAR(20)  |
| SupplierName | VARCHAR(100) |
| City         | VARCHAR(50)  |
| State        | VARCHAR(50)  |
| Country      | VARCHAR(50)  |
| LeadTimeDays | INT          |
| Rating       | DECIMAL(3,2) |

dim.DimCustomer
| Column       | Data Type    |
| ------------ | ------------ |
| CustomerKey  | INT IDENTITY |
| CustomerCode | VARCHAR(20)  |
| CustomerName | VARCHAR(100) |
| City         | VARCHAR(50)  |
| State        | VARCHAR(50)  |
| Country      | VARCHAR(50)  |
| CustomerType | VARCHAR(30)  |

dim.DimWarehouse
| Column        | Data Type    |
| ------------- | ------------ |
| WarehouseKey  | INT IDENTITY |
| WarehouseCode | VARCHAR(20)  |
| WarehouseName | VARCHAR(100) |
| Region        | VARCHAR(50)  |
| Capacity      | INT          |
| Manager       | VARCHAR(100) |

dim.DimEmployee
| Column       | Data Type    |
| ------------ | ------------ |
| EmployeeKey  | INT IDENTITY |
| EmployeeCode | VARCHAR(20)  |
| EmployeeName | VARCHAR(100) |
| Department   | VARCHAR(50)  |
| Designation  | VARCHAR(50)  |

dim.DimProductionLine
| Column            | Data Type    |
| ----------------- | ------------ |
| ProductionLineKey | INT IDENTITY |
| LineCode          | VARCHAR(20)  |
| LineName          | VARCHAR(100) |
| CapacityPerDay    | INT          |



## 6. Fact tables

fact.FactPurchase
| Column                 |
| ---------------------- |
| PurchaseKey (IDENTITY) |
| DateKey                |
| ProductKey             |
| SupplierKey            |
| WarehouseKey           |
| EmployeeKey            |
| PurchaseOrderNumber    |
| OrderedQty             |
| ReceivedQty            |
| RejectedQty            |
| UnitCost               |
| PurchaseAmount         |

fact.FactSales
| Column           |
| ---------------- |
| SalesKey         |
| DateKey          |
| ProductKey       |
| CustomerKey      |
| WarehouseKey     |
| EmployeeKey      |
| SalesOrderNumber |
| OrderedQty       |
| ShippedQty       |
| UnitPrice        |
| SalesAmount      |
| DiscountAmount   |
| Profit           |

fact.FactInventoryMovement
| Column               |
| -------------------- |
| InventoryMovementKey |
| DateKey              |
| ProductKey           |
| WarehouseKey         |
| MovementType         |
| MovementQty          |
| MovementValue        |

fact.FactInventorySnapshot
| Column       |
| ------------ |
| SnapshotKey  |
| DateKey      |
| ProductKey   |
| WarehouseKey |
| OpeningQty   |
| ClosingQty   |
| AvailableQty |
| ReservedQty  |

fact.FactProduction
| Column                |
| --------------------- |
| ProductionKey         |
| DateKey               |
| ProductKey            |
| ProductionLineKey     |
| EmployeeKey           |
| ProductionOrderNumber |
| PlannedQty            |
| ProducedQty           |
| RejectedQty           |
| ProductionCost        |
| MachineHours          |
| LabourHours           |



## 7. Relationships

DimDate
   │
   ├────────────┐
   │            │
   ▼            ▼
FactPurchase  FactSales
      │           │
      │           │
      ▼           ▼
DimProduct ◄──────┘

DimSupplier ─► FactPurchase

DimCustomer ─► FactSales

DimWarehouse ─► Purchase
              ├► Sales
              ├► InventoryMovement
              └► InventorySnapshot

DimEmployee ─► Purchase
            ├► Sales
            └► Production

DimProductionLine ─► FactProduction

## 8. Indexing strategy

For performance:

Clustered Primary Key on each surrogate key.
Non-clustered indexes on foreign keys in fact tables (e.g., DateKey, ProductKey, WarehouseKey).
Unique indexes on business keys such as ProductCode, SupplierCode, and CustomerCode.