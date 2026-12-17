# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:20Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CompareConfiguratorVehicle", 
    "absolute_import", 
    "g_cmpConfiguratorVehicle"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CompareConfiguratorVehicle__vehicle", 
    "clear", 
    "isPresent", 
    "item", 
    "setVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_vehicle.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.isPresent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_vehicle.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_vehicle.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.isPresent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.setVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle.item (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_vehicle._CompareConfiguratorVehicle — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:20Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
