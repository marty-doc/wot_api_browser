# FLBattleUpgradeReserves runtime API

- Module: FLBattleUpgradeReserves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:46Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### FLBattleUpgradeReserves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BigWorld", 
    "FLBattleUpgradeReserves", 
    "absolute_import", 
    "randomReservesEvents"
  ]
}

### FLBattleUpgradeReserves.FLBattleUpgradeReserves

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_upgradeReadinessTime"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLBattleUpgradeReserves.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLBattleUpgradeReserves.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.set_upgradeReadinessTime

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLBattleUpgradeReserves.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLBattleUpgradeReserves.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FLBattleUpgradeReserves.FLBattleUpgradeReserves — DECLARES_METHOD → FLBattleUpgradeReserves.FLBattleUpgradeReserves.onEnterWorld (Runtime class dictionary)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves — DECLARES_METHOD → FLBattleUpgradeReserves.FLBattleUpgradeReserves.onLeaveWorld (Runtime class dictionary)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves — DECLARES_METHOD → FLBattleUpgradeReserves.FLBattleUpgradeReserves.set_upgradeReadinessTime (Runtime class dictionary)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLBattleUpgradeReserves — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- FLBattleUpgradeReserves — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:46Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
