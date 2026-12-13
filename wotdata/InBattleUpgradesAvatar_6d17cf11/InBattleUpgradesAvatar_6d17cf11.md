# InBattleUpgradesAvatar runtime API

- Module: InBattleUpgradesAvatar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:37Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### InBattleUpgradesAvatar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 9, 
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
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.testAvatarMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

### InBattleUpgradesAvatar.InBattleUpgradesAvatar.vehicleUpgradeResponse

- Kind: method
- Signature: (self, intCDs, reasons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradesAvatar.InBattleUpgradesAvatar"
}

### InBattleUpgradesAvatar.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### InBattleUpgradesAvatar.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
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

- 2026-12-13T12:32:37Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
