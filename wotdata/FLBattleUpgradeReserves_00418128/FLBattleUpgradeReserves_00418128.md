# FLBattleUpgradeReserves runtime API

- Module: FLBattleUpgradeReserves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:29Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### FLBattleUpgradeReserves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 7, 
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
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves"
}

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves"
}

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.set_upgradeReadinessTime

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves"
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

- 2026-12-12T22:40:29Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
