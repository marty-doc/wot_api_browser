# story_mode.gui.battle_control.arena_info.player_format runtime API

- Module: story_mode.gui.battle_control.arena_info.player_format
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:25Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.arena_info.player_format

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "PlayerFormatResult", 
    "StoryModeNameFormatter", 
    "absolute_import", 
    "i18n", 
    "player_format"
  ]
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PlayerFormatResult(playerFullName, playerName, playerFakeName, clanAbbrev, regionCode, vehicleName)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clanAbbrev", 
    "playerFakeName", 
    "playerFullName", 
    "playerName", 
    "regionCode", 
    "vehicleName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PlayerFormatResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PlayerFormatResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFakeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFullName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.playerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.regionCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### story_mode.gui.battle_control.arena_info.player_format.StoryModeNameFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter"
  ]
}

### story_mode.gui.battle_control.arena_info.player_format.StoryModeNameFormatter.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_info.player_format.StoryModeNameFormatter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_METHOD → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult._asdict (Runtime class dictionary)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_METHOD → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult._make (Runtime class dictionary)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_METHOD → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult._replace (Runtime class dictionary)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.clanAbbrev (Runtime property descriptor)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFakeName (Runtime property descriptor)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFullName (Runtime property descriptor)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.playerName (Runtime property descriptor)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.regionCode (Runtime property descriptor)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult.vehicleName (Runtime property descriptor)
- story_mode.gui.battle_control.arena_info.player_format.PlayerFormatResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.battle_control.arena_info.player_format.StoryModeNameFormatter — DECLARES_METHOD → story_mode.gui.battle_control.arena_info.player_format.StoryModeNameFormatter.format (Runtime class dictionary)
- story_mode.gui.battle_control.arena_info.player_format.StoryModeNameFormatter — INHERITS → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter (Runtime class __bases__)
- story_mode.gui.battle_control.arena_info.player_format — IMPORTS → gui.battle_control.arena_info.player_format (Runtime module namespace reference)
- story_mode.gui.battle_control.arena_info.player_format — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:25Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
