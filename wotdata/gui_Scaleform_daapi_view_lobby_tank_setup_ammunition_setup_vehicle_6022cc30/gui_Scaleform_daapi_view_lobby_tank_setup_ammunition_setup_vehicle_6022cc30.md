# gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:20Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IItemsCache", 
    "_TankSetupVehicle", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_tankSetupVehicle"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankSetupVehicle__vehicle", 
    "_itemsCache", 
    "defaultItem", 
    "dispose", 
    "isPresent", 
    "item", 
    "setVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.defaultItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_vehicle.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.isPresent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_vehicle.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_vehicle.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.isPresent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.setVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.defaultItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle.item (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle._TankSetupVehicle — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:20Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
