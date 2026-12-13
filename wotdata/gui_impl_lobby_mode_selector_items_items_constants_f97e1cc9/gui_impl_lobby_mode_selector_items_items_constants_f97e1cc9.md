# gui.impl.lobby.mode_selector.items.items_constants runtime API

- Module: gui.impl.lobby.mode_selector.items.items_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:31Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.items_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COLUMN_SETTINGS", 
    "DEFAULT_COLUMN", 
    "DEFAULT_MODE_SETTING", 
    "DEFAULT_PRIORITY", 
    "Enum", 
    "ModeSelectorColumns", 
    "ModeSelectorRewardID", 
    "PREBATTLE_ACTION_NAME", 
    "typing"
  ]
}

### gui.impl.lobby.mode_selector.items.items_constants.DEFAULT_COLUMN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.mode_selector.items.items_constants.DEFAULT_MODE_SETTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.mode_selector.items.items_constants.DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.mode_selector.items.items_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.mode_selector.items.items_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.items_constants.Enum"
}

### gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorColumns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COLUMN_0", 
    "COLUMN_1", 
    "COLUMN_2", 
    "COLUMN_3", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorColumns._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorColumns"
}

### gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mode_selector.items.items_constants.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.mode_selector.items.items_constants.Enum — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.items_constants.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.items_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorColumns — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorColumns._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorColumns — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.items_constants.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.items_constants.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.items_constants — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:31Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
