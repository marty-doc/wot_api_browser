# gui.impl.lobby.hangar.random.sound_manager runtime API

- Module: gui.impl.lobby.hangar.random.sound_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:43Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.random.sound_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL_VEHICLES_SOUND_SPACE", 
    "CommonSoundSpaceSettings", 
    "EASY_TANK_EQUIP_SOUND_SPACE", 
    "HangarSoundStates", 
    "PLAY_LISTS_SOUND_SPACE", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "SOUND_ALL_VEHICLES_ENTERED", 
    "SOUND_ALL_VEHICLES_EXITED", 
    "States", 
    "StatesGroup", 
    "absolute_import"
  ]
}

### gui.impl.lobby.hangar.random.sound_manager.ALL_VEHICLES_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings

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

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.EASY_TANK_EQUIP_SOUND_SPACE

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
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.random.sound_manager.PLAY_LISTS_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.random.sound_manager.RANDOM_HANGAR_SOUND_SPACE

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

### gui.impl.lobby.hangar.random.sound_manager.SOUND_ALL_VEHICLES_ENTERED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.random.sound_manager.SOUND_ALL_VEHICLES_EXITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.random.sound_manager.States

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.random.sound_manager.StatesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.StatesGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.States — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:43Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
