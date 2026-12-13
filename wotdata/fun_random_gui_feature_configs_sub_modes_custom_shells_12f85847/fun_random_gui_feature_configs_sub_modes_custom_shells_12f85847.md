# fun_random.gui.feature.configs.sub_modes.custom_shells runtime API

- Module: fun_random.gui.feature.configs.sub_modes.custom_shells
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:53Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.sub_modes.custom_shells

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FunCustomShellsSource", 
    "FunSubModeCustomShellConfigModel", 
    "FunSubModeCustomShellLayoutConfigModel", 
    "FunSubModeCustomShellSlotConfigModel", 
    "FunSubModeCustomShellsConfigModel", 
    "absolute_import", 
    "fields", 
    "funSubModeCustomShellLayoutSchema", 
    "funSubModeCustomShellSchema", 
    "funSubModeCustomShellSlotSchema", 
    "funSubModeCustomShellsSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CUSTOM", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellConfigModel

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

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellLayoutConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "shellCount", 
    "shellIndex", 
    "shellSource", 
    "slotIndex"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellSlotConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "command", 
    "imageOverride", 
    "tooltipOverride"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel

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

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel.exists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellLayoutConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellSlotConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel — DECLARES_PROPERTY → fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells — IMPORTS → dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_shells — IMPORTS → dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_shells — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_shells — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:06Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 10 relationships.
