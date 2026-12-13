# comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:48Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DIVISION_MAP", 
    "Division", 
    "R", 
    "RANK_MAP", 
    "Rank", 
    "absolute_import", 
    "backport", 
    "getDivisionLocale", 
    "getRankLocale"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "D", 
    "E", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.getDivisionLocale

- Kind: function
- Signature: (division)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.getRankLocale

- Kind: function
- Signature: (rank)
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

- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:00Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
