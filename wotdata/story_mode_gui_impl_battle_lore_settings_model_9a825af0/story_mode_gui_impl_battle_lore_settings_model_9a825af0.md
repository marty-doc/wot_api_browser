# story_mode.gui.impl.battle.lore_settings_model runtime API

- Module: story_mode.gui.impl.battle.lore_settings_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:04Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.battle.lore_settings_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EpilogueLoreModel", 
    "GameParamsScopeFlags", 
    "LoreSettingsModel", 
    "MissionLoreModel", 
    "ResMgr", 
    "_LORE_SETTINGS_PATH", 
    "absolute_import", 
    "epilogueLoreSchema", 
    "fields", 
    "getLoreSettings", 
    "loreSchema", 
    "missionLoreSchema", 
    "models", 
    "schemas", 
    "section2dict", 
    "soundSchema", 
    "typing", 
    "validate"
  ]
}

### story_mode.gui.impl.battle.lore_settings_model.EpilogueLoreModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "music", 
    "vo"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.gui.impl.battle.lore_settings_model.LoreSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "epilogue", 
    "mission"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.impl.battle.lore_settings_model.MissionLoreModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "battleMusic", 
    "id", 
    "music", 
    "vo"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.impl.battle.lore_settings_model._LORE_SETTINGS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.battle.lore_settings_model.getLoreSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/lore_settings_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.battle.lore_settings_model.soundSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode_common.configs.sounds_schema.SoundSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.battle.lore_settings_model.EpilogueLoreModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model.LoreSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model.MissionLoreModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model — EXPOSES_RUNTIME_INSTANCE → story_mode_common.configs.sounds_schema.SoundSchema (Instance found in module global namespace)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → ResMgr (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → section2dict (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:04Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 12 relationships.
