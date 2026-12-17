# gui.impl.lobby.common.presenters.currnet_vehicles_filter_component runtime API

- Module: gui.impl.lobby.common.presenters.currnet_vehicles_filter_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:22Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CurrentVehicleFilterComponent", 
    "Event", 
    "IItemsCache", 
    "IVehicleFilter", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "logging", 
    "typing"
  ]
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CurrentVehicleFilterComponent__createVehiclesDict", 
    "_CurrentVehicleFilterComponent__onVehicleChanged", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache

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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache", 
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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache", 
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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache", 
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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache", 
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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter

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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter", 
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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter", 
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

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.g_currentVehicle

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

- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.destroy (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.criteria (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.vehicles (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.destroy (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter — DECLARES_METHOD → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.criteria (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.vehicles (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:22Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 26 relationships.
