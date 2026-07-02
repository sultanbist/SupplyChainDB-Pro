/******************************************************************************
 Project        : SupplyChainDW-Pro
 Script         : Project_Audit_v1.sql
 Purpose        : Complete Database Audit
 Author         : Sultan Singh
******************************************************************************/

USE SupplyChainDW;
GO

SET NOCOUNT ON;

PRINT REPLICATE('=',80);
PRINT 'SUPPLY CHAINDW DATABASE AUDIT';
PRINT 'Generated : ' + CONVERT(varchar(30),GETDATE(),120);
PRINT REPLICATE('=',80);

------------------------------------------------------------
-- 1. DATABASE INFORMATION
------------------------------------------------------------
PRINT '';
PRINT '===== DATABASE INFORMATION =====';

SELECT
    DB_NAME()            AS DatabaseName,
    @@SERVERNAME         AS ServerName,
    SUSER_SNAME()        AS LoginName,
    GETDATE()            AS AuditDate;

------------------------------------------------------------
-- 2. SCHEMAS
------------------------------------------------------------
PRINT '';
PRINT '===== SCHEMAS =====';

SELECT
    schema_id,
    name AS SchemaName
FROM sys.schemas
ORDER BY name;

------------------------------------------------------------
-- 3. TABLES
------------------------------------------------------------
PRINT '';
PRINT '===== TABLES =====';

SELECT
    s.name AS SchemaName,
    t.name AS TableName,
    t.create_date,
    t.modify_date
FROM sys.tables t
JOIN sys.schemas s
ON t.schema_id=s.schema_id
ORDER BY
    s.name,
    t.name;

------------------------------------------------------------
-- 4. TABLE STRUCTURE
------------------------------------------------------------
PRINT '';
PRINT '===== TABLE STRUCTURE =====';

SELECT
    TABLE_SCHEMA,
    TABLE_NAME,
    ORDINAL_POSITION,
    COLUMN_NAME,
    DATA_TYPE,
    CHARACTER_MAXIMUM_LENGTH,
    NUMERIC_PRECISION,
    IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
ORDER BY
TABLE_SCHEMA,
TABLE_NAME,
ORDINAL_POSITION;

------------------------------------------------------------
-- 5. PRIMARY KEYS
------------------------------------------------------------
PRINT '';
PRINT '===== PRIMARY KEYS =====';

SELECT
    KU.TABLE_SCHEMA,
    KU.TABLE_NAME,
    KU.COLUMN_NAME
FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS TC
JOIN INFORMATION_SCHEMA.KEY_COLUMN_USAGE KU
ON TC.CONSTRAINT_NAME=KU.CONSTRAINT_NAME
WHERE TC.CONSTRAINT_TYPE='PRIMARY KEY'
ORDER BY
KU.TABLE_SCHEMA,
KU.TABLE_NAME;

------------------------------------------------------------
-- 6. FOREIGN KEYS
------------------------------------------------------------
PRINT '';
PRINT '===== FOREIGN KEYS =====';

SELECT

    fk.name AS ForeignKey,

    OBJECT_SCHEMA_NAME(fk.parent_object_id) AS ChildSchema,

    OBJECT_NAME(fk.parent_object_id) AS ChildTable,

    OBJECT_SCHEMA_NAME(fk.referenced_object_id) AS ParentSchema,

    OBJECT_NAME(fk.referenced_object_id) AS ParentTable

FROM sys.foreign_keys fk
ORDER BY ChildTable;

------------------------------------------------------------
-- 7. IDENTITY COLUMNS
------------------------------------------------------------
PRINT '';
PRINT '===== IDENTITY COLUMNS =====';

SELECT

OBJECT_SCHEMA_NAME(object_id) AS SchemaName,

OBJECT_NAME(object_id) AS TableName,

name AS IdentityColumn,

seed_value,

increment_value

FROM sys.identity_columns
ORDER BY
SchemaName,
TableName;

------------------------------------------------------------
-- 8. INDEXES
------------------------------------------------------------
PRINT '';
PRINT '===== INDEXES =====';

SELECT

OBJECT_SCHEMA_NAME(object_id) AS SchemaName,

OBJECT_NAME(object_id) AS TableName,

name AS IndexName,

type_desc

FROM sys.indexes
WHERE index_id>0
ORDER BY
SchemaName,
TableName;

------------------------------------------------------------
-- 9. ROW COUNTS
------------------------------------------------------------
PRINT '';
PRINT '===== ROW COUNTS =====';

SELECT

s.name AS SchemaName,

t.name AS TableName,

SUM(p.rows) AS TotalRows

FROM sys.tables t

JOIN sys.schemas s
ON t.schema_id=s.schema_id

JOIN sys.partitions p
ON t.object_id=p.object_id

WHERE p.index_id IN (0,1)

GROUP BY

s.name,
t.name

ORDER BY

s.name,
t.name;

------------------------------------------------------------
-- 10. EMPTY TABLES
------------------------------------------------------------
PRINT '';
PRINT '===== EMPTY TABLES =====';

SELECT

s.name AS SchemaName,

t.name AS TableName,

SUM(p.rows) AS TotalRows

FROM sys.tables t

JOIN sys.schemas s
ON t.schema_id=s.schema_id

JOIN sys.partitions p
ON t.object_id=p.object_id

WHERE p.index_id IN (0,1)

GROUP BY

s.name,
t.name

HAVING SUM(p.rows)=0

ORDER BY

s.name,
t.name;

------------------------------------------------------------
-- 11. STORAGE
------------------------------------------------------------
PRINT '';
PRINT '===== TABLE STORAGE =====';

EXEC sp_spaceused;

------------------------------------------------------------
-- 12. STORED PROCEDURES
------------------------------------------------------------
PRINT '';
PRINT '===== STORED PROCEDURES =====';

SELECT

SCHEMA_NAME(schema_id) AS SchemaName,

name

FROM sys.procedures

ORDER BY

SchemaName,
name;

------------------------------------------------------------
-- 13. VIEWS
------------------------------------------------------------
PRINT '';
PRINT '===== VIEWS =====';

SELECT

TABLE_SCHEMA,

TABLE_NAME

FROM INFORMATION_SCHEMA.VIEWS

ORDER BY

TABLE_SCHEMA,
TABLE_NAME;

------------------------------------------------------------
-- 14. FUNCTIONS
------------------------------------------------------------
PRINT '';
PRINT '===== FUNCTIONS =====';

SELECT

SCHEMA_NAME(schema_id) AS SchemaName,

name,

type_desc

FROM sys.objects

WHERE type IN ('FN','TF','IF')

ORDER BY

SchemaName,
name;

PRINT '';
PRINT REPLICATE('=',80);
PRINT 'AUDIT COMPLETED';
PRINT REPLICATE('=',80);

SET NOCOUNT OFF;
GO