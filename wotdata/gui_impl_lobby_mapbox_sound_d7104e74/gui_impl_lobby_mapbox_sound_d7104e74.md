# gui.impl.lobby.mapbox.sound runtime API

- Module: gui.impl.lobby.mapbox.sound
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:01Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mapbox.sound

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CommonSoundSpaceSettings", 
    "Enum", 
    "MapBoxSounds", 
    "Sounds", 
    "WWISE", 
    "getMapboxViewSoundSpace", 
    "playSound"
  ]
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings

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

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mapbox.sound.Enum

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

### gui.impl.lobby.mapbox.sound.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.sound.Enum", 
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

### gui.impl.lobby.mapbox.sound.MapBoxSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mapbox.sound.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mapbox.sound.getMapboxViewSoundSpace

- Kind: function
- Signature: (enterEvent=, exitEvent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enterEvent", 
      "exitEvent"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/sound.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.sound.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/sound.py", 
    "first_line": 31, 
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

- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.Enum — DECLARES_METHOD → gui.impl.lobby.mapbox.sound.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.MapBoxSounds — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.Sounds — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:01Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
