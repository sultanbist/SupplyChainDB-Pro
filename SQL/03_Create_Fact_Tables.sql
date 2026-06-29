CREATE TABLE fact.FactPurchase
(
    PurchaseKey INT IDENTITY(1,1) PRIMARY KEY,

    DateKey INT NOT NULL,
    ProductKey INT NOT NULL,
    SupplierKey INT NOT NULL,
    WarehouseKey INT NOT NULL,
    EmployeeKey INT NOT NULL,

    PurchaseOrderNumber VARCHAR(30) NOT NULL,

    OrderedQty DECIMAL(18,2) NOT NULL,
    ReceivedQty DECIMAL(18,2) NOT NULL,
    RejectedQty DECIMAL(18,2) NOT NULL,

    UnitCost DECIMAL(18,2) NOT NULL,
    PurchaseAmount DECIMAL(18,2) NOT NULL,

    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE()
);

CREATE TABLE fact.FactSales
(
    SalesKey INT IDENTITY(1,1) PRIMARY KEY,

    DateKey INT NOT NULL,
    ProductKey INT NOT NULL,
    CustomerKey INT NOT NULL,
    WarehouseKey INT NOT NULL,
    EmployeeKey INT NOT NULL,

    SalesOrderNumber VARCHAR(30) NOT NULL,

    OrderedQty DECIMAL(18,2) NOT NULL,
    ShippedQty DECIMAL(18,2) NOT NULL,

    UnitPrice DECIMAL(18,2) NOT NULL,

    SalesAmount DECIMAL(18,2) NOT NULL,

    DiscountAmount DECIMAL(18,2) NOT NULL,

    Profit DECIMAL(18,2) NOT NULL,

    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE()
);

CREATE TABLE fact.FactInventoryMovement
(
    InventoryMovementKey INT IDENTITY(1,1) PRIMARY KEY,

    DateKey INT NOT NULL,
    ProductKey INT NOT NULL,
    WarehouseKey INT NOT NULL,

    MovementType VARCHAR(30) NOT NULL,

    MovementQty DECIMAL(18,2) NOT NULL,

    MovementValue DECIMAL(18,2) NOT NULL,

    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE()
);

ALTER TABLE fact.FactPurchase
ADD CONSTRAINT FK_FactPurchase_Date
FOREIGN KEY (DateKey)
REFERENCES dim.DimDate(DateKey);

ALTER TABLE fact.FactPurchase
ADD CONSTRAINT FK_FactPurchase_Product
FOREIGN KEY (ProductKey)
REFERENCES dim.DimProduct(ProductKey);

ALTER TABLE fact.FactPurchase
ADD CONSTRAINT FK_FactPurchase_Supplier
FOREIGN KEY (SupplierKey)
REFERENCES dim.DimSupplier(SupplierKey);

ALTER TABLE fact.FactPurchase
ADD CONSTRAINT FK_FactPurchase_Warehouse
FOREIGN KEY (WarehouseKey)
REFERENCES dim.DimWarehouse(WarehouseKey);

ALTER TABLE fact.FactPurchase
ADD CONSTRAINT FK_FactPurchase_Employee
FOREIGN KEY (EmployeeKey)
REFERENCES dim.DimEmployee(EmployeeKey);