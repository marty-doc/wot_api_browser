# gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:01Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "ENGINE_MECHANIC_DETECTORS", 
    "EngineMechanicFactory", 
    "absolute_import", 
    "g_paramsCache", 
    "viewitems"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory", 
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

### gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.viewitems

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
    "first_line": 272, 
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

- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.BaseMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics.EngineMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:01Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.
