# gui.battle_results.presenters.packers.team.stats_params_settings runtime API

- Module: gui.battle_results.presenters.packers.team.stats_params_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:21Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.team.stats_params_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "R", 
    "REGULAR_PARAMETERS", 
    "RegularParamType", 
    "ValueType", 
    "_Parameter", 
    "_STR_PATH", 
    "getMileageValue", 
    "getStatsParamValue", 
    "hasArtilleryStrike", 
    "hasStunEfficiency", 
    "isNotPersonalBattleResult", 
    "isPersonalBattleResult", 
    "namedtuple"
  ]
}

### gui.battle_results.presenters.packers.team.stats_params_settings.RegularParamType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### gui.battle_results.presenters.packers.team.stats_params_settings.ValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Parameter(path, stringId, fields, valueType, conditions, extractor, details)

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Parameter object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Parameter object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.details

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.extractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.fields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.stringId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.valueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.stats_params_settings._Parameter"
}

### gui.battle_results.presenters.packers.team.stats_params_settings.getMileageValue

- Kind: function
- Signature: (summarizeInfo, fields, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "summarizeInfo", 
      "fields", 
      "_"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings.getStatsParamValue

- Kind: function
- Signature: (summarizeInfo, fields, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "summarizeInfo", 
      "fields", 
      "_"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings.hasArtilleryStrike

- Kind: function
- Signature: (summarizeInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings.hasStunEfficiency

- Kind: function
- Signature: (summarizeInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings.isNotPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings.isPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "battleResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.stats_params_settings.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.team.stats_params_settings.RegularParamType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.stats_params_settings.ValueType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_METHOD → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_METHOD → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_METHOD → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.conditions (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.details (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.extractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.fields (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.path (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.stringId (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.stats_params_settings._Parameter.valueType (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.stats_params_settings._Parameter — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:21Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 13 relationships.
