# InBattleUpgrades runtime API

- Module: InBattleUpgrades
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:33Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### InBattleUpgrades

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "InBattleUpgrades", 
    "UpgradeInProgressComponent", 
    "absolute_import", 
    "noexcept", 
    "onBattleRoyalePrerequisites"
  ]
}

### InBattleUpgrades.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### InBattleUpgrades.InBattleUpgrades

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_InBattleUpgrades__onVehicleUpgraded", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onVehicleUpgraded", 
    "set_upgradeReadinessTime", 
    "testClientMethod", 
    "upgradeVehicle"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### InBattleUpgrades.InBattleUpgrades._InBattleUpgrades__onVehicleUpgraded

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### InBattleUpgrades.InBattleUpgrades.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### InBattleUpgrades.InBattleUpgrades.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### InBattleUpgrades.InBattleUpgrades.onVehicleUpgraded

- Kind: method
- Signature: (self, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newVehCompactDescr", 
      "newVehOutfitCompactDescr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgrades.InBattleUpgrades.set_upgradeReadinessTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgrades.InBattleUpgrades.testClientMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgrades.InBattleUpgrades.upgradeVehicle

- Kind: method
- Signature: (self, indCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgrades.InBattleUpgrades", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgrades.UpgradeInProgressComponent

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

### InBattleUpgrades.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### InBattleUpgrades.onBattleRoyalePrerequisites

- Kind: function
- Signature: (vehicle, oldTypeDescriptor, forceReloading)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "oldTypeDescriptor", 
      "forceReloading"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/InBattleUpgrades.py", 
    "first_line": 75, 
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

- InBattleUpgrades.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades._InBattleUpgrades__onVehicleUpgraded (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades.onEnterWorld (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades.onLeaveWorld (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades.onVehicleUpgraded (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades.set_upgradeReadinessTime (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades.testClientMethod (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — DECLARES_METHOD → InBattleUpgrades.InBattleUpgrades.upgradeVehicle (Runtime class dictionary)
- InBattleUpgrades.InBattleUpgrades — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgrades.UpgradeInProgressComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- InBattleUpgrades — IMPORTS → BigWorld (Runtime module namespace reference)
- InBattleUpgrades — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:33Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
