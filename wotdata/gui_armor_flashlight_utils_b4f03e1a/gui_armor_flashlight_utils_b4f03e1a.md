# gui.armor_flashlight.utils runtime API

- Module: gui.armor_flashlight.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:05Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.armor_flashlight.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 6, 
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
  "attribute_count": 11, 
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
  "owner_class": "gui.armor_flashlight.utils.TankPartNames"
}

### gui.armor_flashlight.utils.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.utils.TankPartNames"
}

### gui.armor_flashlight.utils._convertMatInfo

- Kind: function
- Signature: (matInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.armor_flashlight.utils.getAllMatInfos

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:42:53Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
