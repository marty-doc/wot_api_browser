# fun_random.gui.feature.configs.sub_modes.sub_mode runtime API

- Module: fun_random.gui.feature.configs.sub_modes.sub_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:53Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.sub_modes.sub_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Dict", 
    "FunSubModeCompositeConfigurationModel", 
    "FunSubModeConfigurationModel", 
    "FunSubModeCustomAbilitiesConfigModel", 
    "FunSubModeCustomShellsConfigModel", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "fields", 
    "funSubModeCompositeConfigurationSchema", 
    "funSubModeConfigurationSchema", 
    "funSubModeCustomAbilitiesSchema", 
    "funSubModeCustomShellsSchema", 
    "gameModeConfigurationSchema", 
    "models", 
    "schemas"
  ]
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCompositeConfigurationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "common", 
    "subMode"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeConfigurationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "assetsPointer", 
    "customAbilities", 
    "customShells", 
    "hasBattleQueueWarning", 
    "isExclusiveHelpPages", 
    "pbsEfficiency", 
    "showInfoPageOnFirstVisit"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "abilities", 
    "exists", 
    "layouts", 
    "slots"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel.exists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel"
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "exists", 
    "layouts", 
    "shells", 
    "slots"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel.exists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel"
}

### fun_random.gui.feature.configs.sub_modes.sub_mode.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.configs.sub_modes.sub_mode.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCompositeConfigurationModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeConfigurationModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel — DECLARES_PROPERTY → fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel — DECLARES_PROPERTY → fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode — IMPORTS → dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.sub_mode — IMPORTS → dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.sub_mode — IMPORTS → dict2model.schemas (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:06Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 11 relationships.
