# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/StorageDevicesTabViewMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 5d1e1e43973f68c8d9dcebf07603e3f7359f8490
- Status: **BYTECODE_DECOMPILED**
- Module: StorageDevicesTabViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StorageDevicesTabViewMeta — class (line 4)
  - Bases: FiltrableInventoryCategoryByVehicleTabView
- StorageDevicesTabViewMeta.as_initModulesFilterS — method (line 6)
  - Arguments: self; data
- StorageDevicesTabViewMeta.as_setBalanceValueS — method (line 10)
  - Arguments: self; value

## Imports and inheritance

- StorageDevicesTabViewMeta -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_vehicle (IMPORTS, line 2)
- StorageDevicesTabViewMeta.StorageDevicesTabViewMeta -> FiltrableInventoryCategoryByVehicleTabView (INHERITS, line 4)

## Function and method calls

- StorageDevicesTabViewMeta.as_initModulesFilterS -> self._isDAAPIInited (line 7)
- StorageDevicesTabViewMeta.as_initModulesFilterS -> self.flashObject.as_initModulesFilter (line 8)
- StorageDevicesTabViewMeta.as_setBalanceValueS -> self._isDAAPIInited (line 11)
- StorageDevicesTabViewMeta.as_setBalanceValueS -> self.flashObject.as_setBalanceValue (line 12)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_initModulesFilter [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_setBalanceValue [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)

## Control flow and exception handling

- IF in StorageDevicesTabViewMeta.as_initModulesFilterS (line 7)
- RETURN in StorageDevicesTabViewMeta.as_initModulesFilterS (line 8)
- IF in StorageDevicesTabViewMeta.as_setBalanceValueS (line 11)
- RETURN in StorageDevicesTabViewMeta.as_setBalanceValueS (line 12)

## Name references

- self in StorageDevicesTabViewMeta.as_initModulesFilterS (line 7)
- self in StorageDevicesTabViewMeta.as_initModulesFilterS (line 8)
- data in StorageDevicesTabViewMeta.as_initModulesFilterS (line 8)
- self in StorageDevicesTabViewMeta.as_setBalanceValueS (line 11)
- self in StorageDevicesTabViewMeta.as_setBalanceValueS (line 12)
- value in StorageDevicesTabViewMeta.as_setBalanceValueS (line 12)
