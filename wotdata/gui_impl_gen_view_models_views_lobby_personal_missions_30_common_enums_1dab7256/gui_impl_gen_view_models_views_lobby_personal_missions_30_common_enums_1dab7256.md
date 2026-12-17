# gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums runtime API

- Module: gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:15:16Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Enum", 
    "MissionCategory", 
    "OperationState", 
    "ParamTooltipType"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "LOCKED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOM_SIMPLE", 
    "PM3_POINTS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:15:16Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
