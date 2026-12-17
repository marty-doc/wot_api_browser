# comp7_light.gui.impl.gen.view_models.views.lobby.enums runtime API

- Module: comp7_light.gui.impl.gen.view_models.views.lobby.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:55Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.gen.view_models.views.lobby.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Enum", 
    "SeasonName"
  ]
}

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum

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

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum", 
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

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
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

- comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum — DECLARES_METHOD → comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)
- comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:55Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
