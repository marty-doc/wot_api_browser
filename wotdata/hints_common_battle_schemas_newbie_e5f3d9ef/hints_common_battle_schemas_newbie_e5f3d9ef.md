# hints_common.battle.schemas.newbie runtime API

- Module: hints_common.battle.schemas.newbie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:28Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### hints_common.battle.schemas.newbie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GameParamsSchema", 
    "NewbieBattleHintsConfigModel", 
    "absolute_import", 
    "configSchema", 
    "fields", 
    "models"
  ]
}

### hints_common.battle.schemas.newbie.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.battle.schemas.newbie.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.newbie.GameParamsSchema"
}

### hints_common.battle.schemas.newbie.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.battle.schemas.newbie.GameParamsSchema"
}

### hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "enabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hints_common.battle.schemas.newbie.GameParamsSchema — DECLARES_METHOD → hints_common.battle.schemas.newbie.GameParamsSchema.getModel (Runtime class dictionary)
- hints_common.battle.schemas.newbie.GameParamsSchema — DECLARES_PROPERTY → hints_common.battle.schemas.newbie.GameParamsSchema.gpKey (Runtime property descriptor)
- hints_common.battle.schemas.newbie.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel — DECLARES_METHOD → hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.battle.schemas.newbie — IMPORTS → dict2model.fields (Runtime module namespace reference)
- hints_common.battle.schemas.newbie — IMPORTS → dict2model.models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:28Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
