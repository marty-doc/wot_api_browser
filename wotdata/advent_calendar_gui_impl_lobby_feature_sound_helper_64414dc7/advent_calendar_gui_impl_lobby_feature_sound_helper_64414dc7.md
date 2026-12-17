# advent_calendar.gui.impl.lobby.feature.sound_helper runtime API

- Module: advent_calendar.gui.impl.lobby.feature.sound_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:57Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.sound_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADVENT_CALENDAR_MAIN_WINDOW_SOUND", 
    "AdventCalendarSounds", 
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "absolute_import"
  ]
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.ADVENT_CALENDAR_MAIN_WINDOW_SOUND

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

### advent_calendar.gui.impl.lobby.feature.sound_helper.AdventCalendarSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ADVENT_CALENDAR_CLOSE", 
    "ADVENT_CALENDAR_ENTER", 
    "ADVENT_CALENDAR_NAME", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings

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

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings", 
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

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings", 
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

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings", 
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

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

### advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar.gui.impl.lobby.feature.sound_helper.AdventCalendarSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.name (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.sound_helper.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.sound_helper — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:57Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
