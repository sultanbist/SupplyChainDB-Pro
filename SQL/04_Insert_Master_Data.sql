```sql
/*
==============================================================
File Name  : 04_Insert_Master_Data.sql
Project    : SupplyChainDB-Pro
Database   : SupplyChainDW
Description: Inserts master data into dimension tables.
Author     : Sultan Singh
==============================================================
*/

USE SupplyChainDW;
GO

/*==============================================================
Insert Inventory Movement Types
==============================================================*/

INSERT INTO dim.DimMovementType
(
    MovementTypeCode,
    MovementTypeName,
    MovementCategory,
    MovementDirection
)
VALUES
('REC', 'Receipt',    'Inbound',  'IN'),
('ISS', 'Issue',      'Outbound', 'OUT'),
('TRF', 'Transfer',   'Internal', 'BOTH'),
('ADJ', 'Adjustment', 'Inventory','BOTH');
GO
```
