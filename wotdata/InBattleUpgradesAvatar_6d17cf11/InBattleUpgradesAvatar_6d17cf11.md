# InBattleUpgradesAvatar runtime API

- Module: InBattleUpgradesAvatar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:34Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### InBattleUpgradesAvatar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "ITEM_TYPES", 
    "InBattleUpgradesAvatar", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "absolute_import", 
    "vehicles"
  ]
}

### InBattleUpgradesAvatar.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_InBattleUpgradesAvatar__upgradeVehicleGun", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "testAvatarMethod", 
    "vehicleUpgradeResponse"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar._InBattleUpgradesAvatar__upgradeVehicleGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradesAvatar.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradesAvatar.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradesAvatar.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.testAvatarMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradesAvatar.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.vehicleUpgradeResponse

- Kind: method
- Signature: (self, intCDs, reasons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCDs", 
      "reasons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgradesAvatar.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgradesAvatar.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### InBattleUpgradesAvatar.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- InBattleUpgradesAvatar.InBattleUpgradesAvatar — DECLARES_METHOD → InBattleUpgradesAvatar.InBattleUpgradesAvatar._InBattleUpgradesAvatar__upgradeVehicleGun (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar — DECLARES_METHOD → InBattleUpgradesAvatar.InBattleUpgradesAvatar.onEnterWorld (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar — DECLARES_METHOD → InBattleUpgradesAvatar.InBattleUpgradesAvatar.onLeaveWorld (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar — DECLARES_METHOD → InBattleUpgradesAvatar.InBattleUpgradesAvatar.testAvatarMethod (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar — DECLARES_METHOD → InBattleUpgradesAvatar.InBattleUpgradesAvatar.vehicleUpgradeResponse (Runtime class dictionary)
- InBattleUpgradesAvatar.InBattleUpgradesAvatar — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgradesAvatar — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- InBattleUpgradesAvatar — IMPORTS → BattleReplay (Runtime module namespace reference)
- InBattleUpgradesAvatar — IMPORTS → BigWorld (Runtime module namespace reference)
- InBattleUpgradesAvatar — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:34Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
