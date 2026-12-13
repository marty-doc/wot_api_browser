# InBattleUpgradeReadiness runtime API

- Module: InBattleUpgradeReadiness
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:37Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### InBattleUpgradeReadiness

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "InBattleUpgradeReadiness", 
    "absolute_import"
  ]
}

### InBattleUpgradeReadiness.InBattleUpgradeReadiness

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### InBattleUpgradeReadiness.InBattleUpgradeReadiness.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradeReadiness.InBattleUpgradeReadiness"
}

### InBattleUpgradeReadiness.InBattleUpgradeReadiness.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InBattleUpgradeReadiness.InBattleUpgradeReadiness"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- InBattleUpgradeReadiness.InBattleUpgradeReadiness — DECLARES_METHOD → InBattleUpgradeReadiness.InBattleUpgradeReadiness.onEnterWorld (Runtime class dictionary)
- InBattleUpgradeReadiness.InBattleUpgradeReadiness — DECLARES_METHOD → InBattleUpgradeReadiness.InBattleUpgradeReadiness.onLeaveWorld (Runtime class dictionary)
- InBattleUpgradeReadiness.InBattleUpgradeReadiness — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgradeReadiness — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:37Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
