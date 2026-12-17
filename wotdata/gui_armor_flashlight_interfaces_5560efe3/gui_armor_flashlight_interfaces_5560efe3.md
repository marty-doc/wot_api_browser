# gui.armor_flashlight.interfaces runtime API

- Module: gui.armor_flashlight.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:44Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.armor_flashlight.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IArmorFlashlightBattleController"
  ]
}

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addHideReason", 
    "removeHideReason", 
    "toggle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.addHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.removeHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/interfaces.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.toggle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/armor_flashlight/interfaces.py", 
    "first_line": 2, 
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

- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController — DECLARES_METHOD → gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.toggle (Runtime class dictionary)
- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:44Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
