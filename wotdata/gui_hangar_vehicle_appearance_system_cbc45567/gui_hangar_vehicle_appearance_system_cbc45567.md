# gui.hangar_vehicle_appearance_system runtime API

- Module: gui.hangar_vehicle_appearance_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:49Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.hangar_vehicle_appearance_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ActivateContext", 
    "BigWorld", 
    "CGF", 
    "HangarAppearanceSystem", 
    "VehicleAppearanceComponent", 
    "Vehicular", 
    "absolute_import", 
    "typing"
  ]
}

### gui.hangar_vehicle_appearance_system.ActivateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ActivateContext(collisions, generalWheelsAnimator, dirtComponent)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "collisions", 
    "dirtComponent", 
    "generalWheelsAnimator"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_vehicle_appearance_system.ActivateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance_system.ActivateContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance_system.ActivateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ActivateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance_system.ActivateContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance_system.ActivateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ActivateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance_system.ActivateContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.hangar_vehicle_appearance_system.ActivateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance_system.ActivateContext"
}

### gui.hangar_vehicle_appearance_system.ActivateContext.dirtComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance_system.ActivateContext"
}

### gui.hangar_vehicle_appearance_system.ActivateContext.generalWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance_system.ActivateContext"
}

### gui.hangar_vehicle_appearance_system.HangarAppearanceSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "_HangarAppearanceSystem__activateAppearance", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.hangar_vehicle_appearance_system.HangarAppearanceSystem._HangarAppearanceSystem__activateAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance_system.HangarAppearanceSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance_system.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance_system.HangarAppearanceSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_vehicle_appearance_system.HangarAppearanceSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance_system.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_vehicle_appearance_system.VehicleAppearanceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_vehicle_appearance_system.ActivateContext — DECLARES_METHOD → gui.hangar_vehicle_appearance_system.ActivateContext._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance_system.ActivateContext — DECLARES_METHOD → gui.hangar_vehicle_appearance_system.ActivateContext._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance_system.ActivateContext — DECLARES_METHOD → gui.hangar_vehicle_appearance_system.ActivateContext._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance_system.ActivateContext — DECLARES_PROPERTY → gui.hangar_vehicle_appearance_system.ActivateContext.collisions (Runtime property descriptor)
- gui.hangar_vehicle_appearance_system.ActivateContext — DECLARES_PROPERTY → gui.hangar_vehicle_appearance_system.ActivateContext.dirtComponent (Runtime property descriptor)
- gui.hangar_vehicle_appearance_system.ActivateContext — DECLARES_PROPERTY → gui.hangar_vehicle_appearance_system.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- gui.hangar_vehicle_appearance_system.ActivateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance_system.HangarAppearanceSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance_system.HangarAppearanceSystem._HangarAppearanceSystem__activateAppearance (Runtime class dictionary)
- gui.hangar_vehicle_appearance_system.HangarAppearanceSystem — DECLARES_METHOD → gui.hangar_vehicle_appearance_system.HangarAppearanceSystem.update (Runtime class dictionary)
- gui.hangar_vehicle_appearance_system.HangarAppearanceSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.hangar_vehicle_appearance_system.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance_system — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.hangar_vehicle_appearance_system — IMPORTS → CGF (Runtime module namespace reference)
- gui.hangar_vehicle_appearance_system — IMPORTS → Vehicular (Runtime module namespace reference)
- gui.hangar_vehicle_appearance_system — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:49Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 15 relationships.
