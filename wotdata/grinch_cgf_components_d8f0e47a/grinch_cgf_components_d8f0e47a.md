# grinch.cgf.components runtime API

- Module: grinch.cgf.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:55Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### grinch.cgf.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ExpirableBase", 
    "ExpirableChasedByMissile", 
    "ExpirableGrinchFrost", 
    "ExpirableGrinchGlue", 
    "ExpirableGrinchSonarMarked", 
    "ExpirableGrinchSonarRevealed", 
    "ExpirableHealingInterrupted", 
    "ExpirableRage", 
    "ExpirableStealth", 
    "ExpirableUndead", 
    "NULL_ENTITY_ID", 
    "VehicleInBase", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch.cgf.components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.components.ComponentProperty"
}

### grinch.cgf.components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.components.ComponentProperty"
}

### grinch.cgf.components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.components.ComponentProperty"
}

### grinch.cgf.components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.components.ComponentProperty"
}

### grinch.cgf.components.ExpirableBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "dynComponentName", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.components.ExpirableChasedByMissile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableGrinchFrost

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableGrinchGlue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableGrinchSonarMarked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableGrinchSonarRevealed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableHealingInterrupted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "currentEndTime", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableRage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableStealth

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.ExpirableUndead

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.components.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.cgf.components.VehicleInBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- grinch.cgf.components.ComponentProperty — DECLARES_METHOD → grinch.cgf.components.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.components.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.components.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.components.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.components.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.components.ExpirableBase — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.components.ExpirableChasedByMissile — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableGrinchFrost — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableGrinchGlue — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableGrinchSonarMarked — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableGrinchSonarRevealed — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableHealingInterrupted — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableRage — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableStealth — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.ExpirableUndead — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.components.VehicleInBase — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:55Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
