# comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings runtime API

- Module: comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:58Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleResults", 
    "COMP7_PARAMETERS_UPDATE", 
    "Comp7ParamType", 
    "EntityCaptured", 
    "R", 
    "RegularParamType", 
    "ValueType", 
    "_Parameter", 
    "absolute_import", 
    "getPoiCapturable", 
    "getStatsParamValue", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREDPOINTSOFINTEREST", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDEALTBYSKILLS", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HEALED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "ROLESKILLUSED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.EntityCaptured

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "POI_CAPTURABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "FLOAT", 
    "INTEGER", 
    "TIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Parameter(path, stringId, fields, valueType, conditions, extractor, details)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditions", 
    "details", 
    "extractor", 
    "fields", 
    "path", 
    "stringId", 
    "valueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Parameter object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Parameter object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.details

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.extractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.fields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.stringId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.valueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.getPoiCapturable

- Kind: function
- Signature: (summarizeInfo, fields, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.getStatsParamValue

- Kind: function
- Signature: (summarizeInfo, fields, _)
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

- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.BattleResults — INHERITS → __builtin__.dict (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.EntityCaptured — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._make (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.conditions (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.details (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.extractor (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.fields (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.path (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.stringId (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.valueType (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:58Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 17 relationships.
