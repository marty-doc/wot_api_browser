# fun_random.gui.feature.configs.common.gamemode runtime API

- Module: fun_random.gui.feature.configs.common.gamemode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:05Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.common.gamemode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GameModeConfigurationModel", 
    "absolute_import", 
    "fields", 
    "gameModeConfigurationSchema", 
    "models", 
    "schemas"
  ]
}

### fun_random.gui.feature.configs.common.gamemode.GameModeConfigurationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "regularBoosters", 
    "regularConsumables", 
    "regularDevices", 
    "regularShells"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.configs.common.gamemode.GameModeConfigurationModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.common.gamemode — IMPORTS → dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.common.gamemode — IMPORTS → dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.common.gamemode — IMPORTS → dict2model.schemas (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:05Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 4 relationships.
