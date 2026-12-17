# story_mode.gui.sound_constants runtime API

- Module: story_mode.gui.sound_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:23Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### story_mode.gui.sound_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ABILITY_CANT_ACTIVATE_SOUND", 
    "ABILITY_ON_COOLDOWN_SOUND", 
    "COMMON_SOUND_SPACE", 
    "CONGRATULATION_MUSIC", 
    "CommonSoundSpaceSettings", 
    "DISTRACTION_ABILITY_ACTIVATE_SOUND", 
    "DISTRACTION_ABILITY_CANCEL_SOUND", 
    "DISTRACTION_ABILITY_SET_SOUND", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "HANGAR_GROUP", 
    "HANGAR_STATE", 
    "POST_BATTLE_MUSIC_LOSE", 
    "POST_BATTLE_MUSIC_WIN", 
    "RECON_ABILITY_ACTIVATE_SOUND", 
    "RECON_ABILITY_CANCEL_SOUND", 
    "RECON_ABILITY_DEACTIVATE_SOUND", 
    "RECON_ABILITY_ENGINE_START_SOUND", 
    "RECON_ABILITY_ENGINE_STOP_SOUND", 
    "RECON_ABILITY_SET_SOUND", 
    "RESPAWN_TIMER_SOUND_EVENT", 
    "RESPAWN_TIMER_STATE_GROUP", 
    "RESPAWN_TIMER_STATE_OFF", 
    "RESPAWN_TIMER_STATE_ON", 
    "SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DESTROYER_SOUND", 
    "SMN_ARCADE_ARTILLERY_SET_SOUND", 
    "SMN_ARCADE_ARTILLERY_STATE_GROUP", 
    "SMN_ARCADE_ARTILLERY_STATE_IN", 
    "SMN_ARCADE_ARTILLERY_STATE_OUT", 
    "SOUND_REMAPPING", 
    "STORY_MODE_SOUND_SPACE", 
    "VDAY_LOOT_CAPTURE_COMPLETE_SOUND", 
    "VDAY_LOOT_CAPTURE_PROGRESS_SOUND", 
    "VDAY_LOOT_CAPTURE_RTPC", 
    "VDAY_LOOT_CAPTURE_START_SOUND", 
    "VDAY_LOOT_CAPTURE_STOP_SOUND", 
    "VDAY_SIXTH_SENSE_RTPC_VALUE", 
    "VDAY_SIXTH_SENSE_SOUND_START", 
    "VDAY_SIXTH_SENSE_SOUND_STOP", 
    "absolute_import"
  ]
}

### story_mode.gui.sound_constants.ABILITY_CANT_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.ABILITY_ON_COOLDOWN_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.COMMON_SOUND_SPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.CONGRATULATION_MUSIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings", 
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

### story_mode.gui.sound_constants.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings", 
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

### story_mode.gui.sound_constants.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings", 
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

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.DISTRACTION_ABILITY_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.DISTRACTION_ABILITY_CANCEL_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.DISTRACTION_ABILITY_SET_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.GAMEMODE_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.GAMEMODE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.GAMEMODE_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.HANGAR_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.HANGAR_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.POST_BATTLE_MUSIC_LOSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.POST_BATTLE_MUSIC_WIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RECON_ABILITY_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RECON_ABILITY_CANCEL_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RECON_ABILITY_DEACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RECON_ABILITY_ENGINE_START_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RECON_ABILITY_ENGINE_STOP_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RECON_ABILITY_SET_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RESPAWN_TIMER_SOUND_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RESPAWN_TIMER_STATE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RESPAWN_TIMER_STATE_OFF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.RESPAWN_TIMER_STATE_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_DESTROYER_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_SET_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_STATE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_STATE_IN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_STATE_OUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.SOUND_REMAPPING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.STORY_MODE_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_COMPLETE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_PROGRESS_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_RTPC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_START_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_STOP_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_SIXTH_SENSE_RTPC_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_SIXTH_SENSE_SOUND_START

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.sound_constants.VDAY_SIXTH_SENSE_SOUND_STOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_METHOD → story_mode.gui.sound_constants.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_METHOD → story_mode.gui.sound_constants.CommonSoundSpaceSettings._make (Runtime class dictionary)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_METHOD → story_mode.gui.sound_constants.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.name (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → story_mode.gui.sound_constants.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.sound_constants — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:23Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 15 relationships.
