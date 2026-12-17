# gui.armor_flashlight.utils runtime API

- Module: gui.armor_flashlight.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:44Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.armor_flashlight.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ArmorFlashlightHideReason", 
    "TankPartNames", 
    "_convertMatInfo", 
    "getAllMatInfos", 
    "typing", 
    "vehicles"
  ]
}

### gui.armor_flashlight.utils.ArmorFlashlightHideReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HE_ROCKET_AIMING_MODE", 
    "USER_HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.utils.TankPartNames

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

### gui.armor_flashlight.utils.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.utils.TankPartNames", 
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

### gui.armor_flashlight.utils.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.utils.TankPartNames", 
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

### gui.armor_flashlight.utils._convertMatInfo

- Kind: function
- Signature: (matInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "matInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/utils.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.utils.getAllMatInfos

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/utils.py", 
    "first_line": 27, 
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

- gui.armor_flashlight.utils.ArmorFlashlightHideReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.utils.TankPartNames — DECLARES_METHOD → gui.armor_flashlight.utils.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.armor_flashlight.utils.TankPartNames — DECLARES_METHOD → gui.armor_flashlight.utils.TankPartNames.getIdx (Runtime class dictionary)
- gui.armor_flashlight.utils.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.utils — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.armor_flashlight.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:44Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
