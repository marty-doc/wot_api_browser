# fun_random.gui.feature.configs.sub_modes.custom_abilities runtime API

- Module: fun_random.gui.feature.configs.sub_modes.custom_abilities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:52Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.sub_modes.custom_abilities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "FunSubModeCustomAbilitiesConfigModel", 
    "FunSubModeCustomAbilityConfigModel", 
    "FunSubModeCustomAbilityLayoutConfigModel", 
    "FunSubModeCustomAbilitySlotConfigModel", 
    "absolute_import", 
    "fields", 
    "funSubModeCustomAbilitiesSchema", 
    "funSubModeCustomAbilityLayoutSchema", 
    "funSubModeCustomAbilitySchema", 
    "funSubModeCustomAbilitySlotSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel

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

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel.exists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel"
}

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "intCD"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityLayoutConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "abilityIndex", 
    "slotIndex"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitySlotConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "command", 
    "tooltipAlias"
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

- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel — DECLARES_PROPERTY → fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityLayoutConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitySlotConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities — IMPORTS → dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_abilities — IMPORTS → dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_abilities — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_abilities — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:05Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 9 relationships.
