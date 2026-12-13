# gui.impl.common.player_satisfaction_rating.player_satisfaction_sound runtime API

- Module: gui.impl.common.player_satisfaction_rating.player_satisfaction_sound
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:37Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Enum", 
    "PlayerSatisfactionRating", 
    "SoundEvents", 
    "SoundGroups", 
    "_RATING_TO_SOUND_MAP", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "playSoundForRating"
  ]
}

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.Enum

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

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.Enum"
}

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.PlayerSatisfactionRating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.SoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BETTER", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.playSoundForRating

- Kind: function
- Signature: (rating)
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

- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.Enum — DECLARES_METHOD → gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.Enum._convert (Runtime class dictionary)
- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.PlayerSatisfactionRating — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound.SoundEvents — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.common.player_satisfaction_rating.player_satisfaction_sound — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:37Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
