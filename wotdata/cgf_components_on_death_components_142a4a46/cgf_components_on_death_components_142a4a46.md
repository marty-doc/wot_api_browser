# cgf_components.on_death_components runtime API

- Module: cgf_components.on_death_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:42Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### cgf_components.on_death_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CGF", 
    "ChangeModelOnDeathComponent", 
    "ComponentProperty", 
    "EffectOnDeathComponent", 
    "SoundOnDeathComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.on_death_components.ChangeModelOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "modelPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.on_death_components.ComponentProperty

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

### cgf_components.on_death_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.on_death_components.ComponentProperty", 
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

### cgf_components.on_death_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

### cgf_components.on_death_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

### cgf_components.on_death_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

### cgf_components.on_death_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

### cgf_components.on_death_components.EffectOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
    "domain", 
    "editorTitle", 
    "effectPath", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.on_death_components.SoundOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "soundPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.on_death_components.registerComponent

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

- cgf_components.on_death_components.ChangeModelOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components.ComponentProperty — DECLARES_METHOD → cgf_components.on_death_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.on_death_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.on_death_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.on_death_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.on_death_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.on_death_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components.EffectOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components.SoundOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:42Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
