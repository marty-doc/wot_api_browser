# story_mode.configs.sm_client_settings runtime API

- Module: story_mode.configs.sm_client_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:24Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### story_mode.configs.sm_client_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BattlesCountSelectorModel", 
    "ClientSettingsModel", 
    "EXTENSION_NAME", 
    "EventMissionSelector", 
    "EventModel", 
    "MissionSelectorsModel", 
    "MissionsDifficulty", 
    "ResMgr", 
    "SoftException", 
    "_CLIENT_SETTINGS_PATH", 
    "_g_clientSettings", 
    "_validateMissionSelectors", 
    "absolute_import", 
    "battlesCountSelectorSchema", 
    "clientSettingsSchema", 
    "eventSchema", 
    "exceptions", 
    "fields", 
    "getClientSettings", 
    "initialize", 
    "missionSelectorsSchema", 
    "models", 
    "os", 
    "schemas", 
    "section2dict", 
    "typing", 
    "validate"
  ]
}

### story_mode.configs.sm_client_settings.BattlesCountSelectorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDifficulty", 
    "hard", 
    "normal"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.configs.sm_client_settings.BattlesCountSelectorModel.getDifficulty

- Kind: method
- Signature: (self, playerBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.configs.sm_client_settings.BattlesCountSelectorModel"
}

### story_mode.configs.sm_client_settings.ClientSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "event"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.configs.sm_client_settings.EXTENSION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.configs.sm_client_settings.EventMissionSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "DEFAULT", 
    "WITH_UNLOCK_MISSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.configs.sm_client_settings.EventModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "missionSelectors"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.configs.sm_client_settings.MissionSelectorsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "active", 
    "battlesCount", 
    "default", 
    "withUnlockMission"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.configs.sm_client_settings.MissionsDifficulty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.configs.sm_client_settings.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### story_mode.configs.sm_client_settings._CLIENT_SETTINGS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.configs.sm_client_settings._validateMissionSelectors

- Kind: function
- Signature: (selectorsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.configs.sm_client_settings.getClientSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.configs.sm_client_settings.initialize

- Kind: function
- Signature: ()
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

- story_mode.configs.sm_client_settings.BattlesCountSelectorModel — DECLARES_METHOD → story_mode.configs.sm_client_settings.BattlesCountSelectorModel.getDifficulty (Runtime class dictionary)
- story_mode.configs.sm_client_settings.BattlesCountSelectorModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings.ClientSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings.EventMissionSelector — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.configs.sm_client_settings.EventMissionSelector — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.configs.sm_client_settings.EventModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings.MissionSelectorsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings.MissionsDifficulty — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.configs.sm_client_settings.MissionsDifficulty — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.configs.sm_client_settings.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- story_mode.configs.sm_client_settings — IMPORTS → ResMgr (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → os (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → section2dict (Runtime module namespace reference)
- story_mode.configs.sm_client_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:24Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 19 relationships.
