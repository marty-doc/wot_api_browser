# vehicle_systems.components.shot_damage_components runtime API

- Module: vehicle_systems.components.shot_damage_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:19Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### vehicle_systems.components.shot_damage_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DamageStickerComponent", 
    "DamageStickerSystem", 
    "Math", 
    "ShotDamageComponent", 
    "TankPartNames", 
    "absolute_import", 
    "registerComponent", 
    "vehicles"
  ]
}

### vehicle_systems.components.shot_damage_components.ComponentProperty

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

### vehicle_systems.components.shot_damage_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty", 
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

### vehicle_systems.components.shot_damage_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

### vehicle_systems.components.shot_damage_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

### vehicle_systems.components.shot_damage_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

### vehicle_systems.components.shot_damage_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

### vehicle_systems.components.shot_damage_components.DamageStickerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "damageSticker", 
    "domain", 
    "editorTitle", 
    "fadeoutTime", 
    "lodDistance", 
    "offset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.shot_damage_components.DamageStickerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Reactions", 
    "StickerActivated", 
    "StickerDeaactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.shot_damage_components.DamageStickerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.shot_damage_components.DamageStickerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/shot_damage_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.shot_damage_components.ShotDamageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.shot_damage_components.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.shot_damage_components.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.shot_damage_components.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.shot_damage_components.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.shot_damage_components.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.shot_damage_components.registerComponent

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

- vehicle_systems.components.shot_damage_components.ComponentProperty — DECLARES_METHOD → vehicle_systems.components.shot_damage_components.ComponentProperty.applyIndex (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.shot_damage_components.ComponentProperty.index (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.shot_damage_components.ComponentProperty.metadata (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.shot_damage_components.ComponentProperty.name (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.shot_damage_components.ComponentProperty.ownerName (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.DamageStickerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.DamageStickerSystem — DECLARES_METHOD → vehicle_systems.components.shot_damage_components.DamageStickerSystem.update (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.DamageStickerSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.ShotDamageComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.TankPartNames — DECLARES_METHOD → vehicle_systems.components.shot_damage_components.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.TankPartNames — DECLARES_METHOD → vehicle_systems.components.shot_damage_components.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.shot_damage_components — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.shot_damage_components — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.shot_damage_components — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:19Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 17 relationships.
