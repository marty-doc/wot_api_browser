# fun_random.gui.feature.configs.modes.mode runtime API

- Module: fun_random.gui.feature.configs.modes.mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:52Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.modes.mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FunModeCompositeConfigurationModel", 
    "FunModeConfigurationModel", 
    "absolute_import", 
    "fields", 
    "funModeAssetsPackConfigurationSchema", 
    "funModeCompositeConfigurationSchema", 
    "funModeConfigurationSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.modes.mode.FunModeCompositeConfigurationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "mode"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.modes.mode.FunModeConfigurationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "assetsPack"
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

- fun_random.gui.feature.configs.modes.mode.FunModeCompositeConfigurationModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.mode.FunModeConfigurationModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.mode — IMPORTS → dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.mode — IMPORTS → dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.mode — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.mode — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:05Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 6 relationships.
