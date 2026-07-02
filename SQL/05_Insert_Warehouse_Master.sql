/*
=========================================================
File: 05_Insert_Warehouse_Master.sql

Purpose:
Insert Warehouse Master Data

Project:
SupplyChainDW

=========================================================
*/

USE SupplyChainDW;
GO

INSERT INTO dim.DimWarehouse
(
    WarehouseCode,
    WarehouseName,
    Region,
    Capacity,
    Manager,
    CreatedDate,
    ModifiedDate
)
VALUES
('WH001','Pune Central Warehouse','West',50000,'Amit Sharma',GETDATE(),GETDATE()),
('WH002','Mumbai Distribution Center','West',30000,'Neha Verma',GETDATE(),GETDATE()),
('WH003','Delhi Regional Warehouse','North',25000,'Rahul Mehta',GETDATE(),GETDATE()),
('WH004','Chennai Regional Warehouse','South',20000,'Priya Nair',GETDATE(),GETDATE()),
('WH005','Bengaluru Finished Goods Warehouse','South',35000,'Suresh Rao',GETDATE(),GETDATE());

GO

SELECT *
FROM dim.DimWarehouse
ORDER BY WarehouseKey;
GO