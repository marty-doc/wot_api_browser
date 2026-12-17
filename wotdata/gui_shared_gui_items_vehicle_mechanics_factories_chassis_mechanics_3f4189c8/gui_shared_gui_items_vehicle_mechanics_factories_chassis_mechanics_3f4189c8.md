# gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:01Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "CHASSIS_MECHANIC_DETECTORS", 
    "ChassisMechanicFactory", 
    "VehicleMechanicKey", 
    "_CHASSIS_MECHANICS", 
    "absolute_import", 
    "g_paramsCache"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams", 
    "getMechanics"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/base_factory.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/base_factory.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr", 
      "mechanics", 
      "withOverrides"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/base_factory.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/chassis_mechanics.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:01Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
