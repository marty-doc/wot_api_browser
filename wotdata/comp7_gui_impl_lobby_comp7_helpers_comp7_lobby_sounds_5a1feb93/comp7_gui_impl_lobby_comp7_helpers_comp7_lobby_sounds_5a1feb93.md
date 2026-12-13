# comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:48Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "Enum", 
    "FlybySounds", 
    "MetaRootViews", 
    "MetaViewSounds", 
    "SoundGroups", 
    "VehicleVideoSounds", 
    "absolute_import", 
    "getComp7MetaSoundSpace", 
    "playComp7MetaViewTabSound", 
    "playSound"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 22, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.Enum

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.Enum"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.FlybySounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "START", 
    "STOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.MetaViewSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ENTER_EVENT", 
    "ENTER_TAB_EVENTS", 
    "EXIT_EVENT", 
    "EXIT_TAB_EVENTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.VehicleVideoSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "END", 
    "PAUSE", 
    "RESUME", 
    "START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.getComp7MetaSoundSpace

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.playComp7MetaViewTabSound

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.playSound

- Kind: function
- Signature: (eventName)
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

- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.Enum — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.Enum._convert (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.FlybySounds — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.MetaViewSounds — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds.VehicleVideoSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_lobby_sounds — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:00Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 28 relationships.
