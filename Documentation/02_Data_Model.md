| Table Name            | Type      | Grain / Purpose                    |
| --------------------- | --------- | ---------------------------------- |
| DimDate               | Dimension | One row per calendar date          |
| DimProduct            | Dimension | One row per product                |
| DimSupplier           | Dimension | One row per supplier               |
| DimCustomer           | Dimension | One row per customer               |
| DimWarehouse          | Dimension | One row per warehouse              |
| FactPurchase          | Fact      | One purchase order line received   |
| FactSales             | Fact      | One sales order line               |
| FactShipment          | Fact      | One shipment line                  |
| FactInventoryMovement | Fact      | One inventory movement transaction |
| FactInventorySnapshot | Fact      | One product per warehouse per day  |

