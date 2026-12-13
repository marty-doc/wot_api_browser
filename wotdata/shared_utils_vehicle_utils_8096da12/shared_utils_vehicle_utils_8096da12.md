# shared_utils.vehicle_utils runtime API

- Module: shared_utils.vehicle_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:56Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### shared_utils.vehicle_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOG_DEBUG", 
    "ModuleDependencies", 
    "NetworkFilters", 
    "TankPartIndexes", 
    "_MODULES_INSTALL_ORDER", 
    "absolute_import", 
    "adisp_process", 
    "createWheelFilters", 
    "dependency", 
    "g_paramsCache", 
    "getMatinfo", 
    "getPreviewInstallerProcessor", 
    "getTypeOfCompactDescr", 
    "vehicles"
  ]
}

### shared_utils.vehicle_utils.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### shared_utils.vehicle_utils.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### shared_utils.vehicle_utils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

### shared_utils.vehicle_utils.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.vehicle_utils.ModuleDependencies

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ModuleDependencies__addConflicted", 
    "_ModuleDependencies__conflictedModulesCD", 
    "_ModuleDependencies__getSuitableModulesForGun", 
    "_ModuleDependencies__hasConflicted", 
    "_ModuleDependencies__initConflictedList", 
    "_ModuleDependencies__stockModules", 
    "_getModule", 
    "_installModule", 
    "clearConflictedModules", 
    "dispose", 
    "getConflictedModules", 
    "getSuitableChassis", 
    "hasConflicted", 
    "updateConflicted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__addConflicted

- Kind: method
- Signature: (self, moduleTypeID, moduleCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun

- Kind: method
- Signature: (self, gunIntCD, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__initConflictedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies._getModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies._installModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies.clearConflictedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies.getConflictedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies.getSuitableChassis

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies.hasConflicted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.ModuleDependencies.updateConflicted

- Kind: method
- Signature: (self, moduleId, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

### shared_utils.vehicle_utils.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.vehicle_utils.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.vehicle_utils.TankPartIndexes"
}

### shared_utils.vehicle_utils.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.vehicle_utils.createWheelFilters

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.vehicle_utils.getMatinfo

- Kind: function
- Signature: (vehicleEntity, partIndex, matKind, isWheeledVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.vehicle_utils.getPreviewInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.vehicle_utils.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- shared_utils.vehicle_utils.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_METHOD → shared_utils.vehicle_utils.IItemsCache.fini (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_METHOD → shared_utils.vehicle_utils.IItemsCache.init (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_METHOD → shared_utils.vehicle_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_METHOD → shared_utils.vehicle_utils.IItemsCache.update (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_PROPERTY → shared_utils.vehicle_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_PROPERTY → shared_utils.vehicle_utils.IItemsCache.items (Runtime property descriptor)
- shared_utils.vehicle_utils.IItemsCache — DECLARES_PROPERTY → shared_utils.vehicle_utils.IItemsCache.waitForSync (Runtime property descriptor)
- shared_utils.vehicle_utils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__addConflicted (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__initConflictedList (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies._getModule (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies._installModule (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies.clearConflictedModules (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies.dispose (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies.getConflictedModules (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies.getSuitableChassis (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies.hasConflicted (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — DECLARES_METHOD → shared_utils.vehicle_utils.ModuleDependencies.updateConflicted (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.vehicle_utils.TankPartIndexes — DECLARES_METHOD → shared_utils.vehicle_utils.TankPartIndexes.getName (Runtime class dictionary)
- shared_utils.vehicle_utils.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.vehicle_utils — IMPORTS → BigWorld (Runtime module namespace reference)
- shared_utils.vehicle_utils — IMPORTS → NetworkFilters (Runtime module namespace reference)
- shared_utils.vehicle_utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- shared_utils.vehicle_utils — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:56Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 27 relationships.
