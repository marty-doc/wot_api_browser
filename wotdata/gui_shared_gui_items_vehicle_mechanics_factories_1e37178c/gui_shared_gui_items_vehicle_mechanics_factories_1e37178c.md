# gui.shared.gui_items.vehicle_mechanics.factories runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:59Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ChassisMechanicFactory", 
    "EngineMechanicFactory", 
    "GunMechanicFactory", 
    "ShellMechanicFactory", 
    "VehicleMechanicFactory", 
    "absolute_import", 
    "base_factory", 
    "chassis_mechanics", 
    "engine_mechanics", 
    "gun_mechanics", 
    "shell_mechanics", 
    "vehicle_mechanis"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/engine_mechanics.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/gun_mechanics.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/gun_mechanics.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/shell_mechanics.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, _, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/vehicle_mechanis.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, _, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/vehicle_mechanis.py", 
    "first_line": 15, 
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

- gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories — IMPORTS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories — IMPORTS → gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories — IMPORTS → gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories — IMPORTS → gui.shared.gui_items.vehicle_mechanics.factories.gun_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories — IMPORTS → gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories — IMPORTS → gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:59Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 18 relationships.
