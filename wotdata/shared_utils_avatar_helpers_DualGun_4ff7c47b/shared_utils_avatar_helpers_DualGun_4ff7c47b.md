# shared_utils.avatar_helpers.DualGun runtime API

- Module: shared_utils.avatar_helpers.DualGun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:56Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### shared_utils.avatar_helpers.DualGun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DUAL_GUN", 
    "DualGunHelper", 
    "absolute_import"
  ]
}

### shared_utils.avatar_helpers.DualGun.DUAL_GUN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE_GUN", 
    "COOLDOWNS", 
    "GUN_STATE", 
    "RELOAD_ORDER"
  ], 
  "bases": []
}

### shared_utils.avatar_helpers.DualGun.DualGunHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "reset", 
    "updateGunReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.avatar_helpers.DualGun.DualGunHelper.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DualGunHelper"
}

### shared_utils.avatar_helpers.DualGun.DualGunHelper.updateGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DualGunHelper"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- shared_utils.avatar_helpers.DualGun.DualGunHelper — DECLARES_METHOD → shared_utils.avatar_helpers.DualGun.DualGunHelper.reset (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DualGunHelper — DECLARES_METHOD → shared_utils.avatar_helpers.DualGun.DualGunHelper.updateGunReloadTime (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DualGunHelper — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:56Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
