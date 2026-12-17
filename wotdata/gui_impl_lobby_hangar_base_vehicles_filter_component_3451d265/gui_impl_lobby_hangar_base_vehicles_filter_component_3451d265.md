# gui.impl.lobby.hangar.base.vehicles_filter_component runtime API

- Module: gui.impl.lobby.hangar.base.vehicles_filter_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:04Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.base.vehicles_filter_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IVehicleFilter", 
    "VehiclesFilterComponent", 
    "_VEHICLE_UPDATES", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewkeys"
  ]
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/hangar_interfaces.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/hangar_interfaces.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._setCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent"
}

### gui.impl.lobby.hangar.base.vehicles_filter_component.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.base.vehicles_filter_component.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.IVehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- gui.impl.lobby.hangar.base.vehicles_filter_component — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.vehicles_filter_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.vehicles_filter_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:04Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 26 relationships.
