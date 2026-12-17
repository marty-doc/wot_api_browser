# grinch.gui.impl.battle runtime API

- Module: grinch.gui.impl.battle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:12Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MarkerTypeEnum", 
    "TeamColorEnum", 
    "Teams", 
    "abilities_panel_ctrl", 
    "absolute_import", 
    "capturable_points_ctrl", 
    "getMarkerTypeModelData", 
    "getTeamColorModelData", 
    "grinch_help_view", 
    "grinch_hud_view", 
    "missile_hud_ctrl", 
    "players_panel_ctrl", 
    "tank_panel_ctrl"
  ]
}

### grinch.gui.impl.battle.MarkerTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BLUE", 
    "CENTRAL", 
    "MAGENTA", 
    "NONE", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.TeamColorEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BLUE", 
    "MAGENTA", 
    "NEUTRAL", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.Teams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.impl.battle.getMarkerTypeModelData

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.getTeamColorModelData

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.battle.MarkerTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.TeamColorEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.Teams — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.abilities_panel_ctrl (Runtime module namespace reference)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.capturable_points_ctrl (Runtime module namespace reference)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.grinch_help_view (Runtime module namespace reference)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.grinch_hud_view (Runtime module namespace reference)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.missile_hud_ctrl (Runtime module namespace reference)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.players_panel_ctrl (Runtime module namespace reference)
- grinch.gui.impl.battle — IMPORTS → grinch.gui.impl.battle.tank_panel_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:12Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 10 relationships.
