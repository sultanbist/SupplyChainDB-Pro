CREATE TABLE dim.DimDate
(
    DateKey INT NOT NULL PRIMARY KEY,
    FullDate DATE NOT NULL,
    Day TINYINT NOT NULL,
    Month TINYINT NOT NULL,
    MonthName VARCHAR(20) NOT NULL,
    Quarter TINYINT NOT NULL,
    Year SMALLINT NOT NULL,
    WeekdayName VARCHAR(20) NOT NULL,
    IsWeekend BIT NOT NULL
);

CREATE TABLE dim.DimProduct
(
    ProductKey INT IDENTITY(1,1) PRIMARY KEY,
    ProductCode VARCHAR(20) NOT NULL UNIQUE,
    ProductName VARCHAR(100) NOT NULL,
    Category VARCHAR(50) NOT NULL,
    SubCategory VARCHAR(50) NULL,
    Brand VARCHAR(50) NULL,
    UnitOfMeasure VARCHAR(20) NOT NULL,
    StandardCost DECIMAL(18,2) NOT NULL,
    LaunchDate DATE NULL,
    Status VARCHAR(20) NOT NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    ModifiedDate DATETIME2 NULL
);

CREATE TABLE dim.DimSupplier
(
    SupplierKey INT IDENTITY(1,1) PRIMARY KEY,
    SupplierCode VARCHAR(20) NOT NULL UNIQUE,
    SupplierName VARCHAR(100) NOT NULL,
    City VARCHAR(50),
    State VARCHAR(50),
    Country VARCHAR(50),
    LeadTimeDays INT,
    Rating DECIMAL(3,2),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    ModifiedDate DATETIME2 NULL
);

CREATE TABLE dim.DimCustomer
(
    CustomerKey INT IDENTITY(1,1) PRIMARY KEY,
    CustomerCode VARCHAR(20) NOT NULL UNIQUE,
    CustomerName VARCHAR(100) NOT NULL,
    City VARCHAR(50),
    State VARCHAR(50),
    Country VARCHAR(50),
    CustomerType VARCHAR(30),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    ModifiedDate DATETIME2 NULL
);

CREATE TABLE dim.DimWarehouse
(
    WarehouseKey INT IDENTITY(1,1) PRIMARY KEY,
    WarehouseCode VARCHAR(20) NOT NULL UNIQUE,
    WarehouseName VARCHAR(100) NOT NULL,
    Region VARCHAR(50),
    Capacity INT,
    Manager VARCHAR(100),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    ModifiedDate DATETIME2 NULL
);

CREATE TABLE dim.DimMovementType 
( MovementTypeKey INT IDENTITY(1,1) PRIMARY KEY, 
MovementTypeCode VARCHAR(20) NOT NULL, 
MovementTypeName VARCHAR(50) NOT NULL, 
MovementCategory VARCHAR(30) NOT NULL, 
MovementDirection VARCHAR(10) NOT NULL, 
CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(), 
ModifiedDate DATETIME2 NULL, 
CONSTRAINT UQ_DimMovementType_Code UNIQUE (MovementTypeCode) );

CREATE TABLE dim.DimEmployee
(
    EmployeeKey INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeCode VARCHAR(20) NOT NULL UNIQUE,
    EmployeeName VARCHAR(100) NOT NULL,
    Department VARCHAR(50),
    Designation VARCHAR(50),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    ModifiedDate DATETIME2 NULL
);

CREATE TABLE dim.DimProductionLine
(
    ProductionLineKey INT IDENTITY(1,1) PRIMARY KEY,
    LineCode VARCHAR(20) NOT NULL UNIQUE,
    LineName VARCHAR(100) NOT NULL,
    CapacityPerDay INT,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    ModifiedDate DATETIME2 NULL
);