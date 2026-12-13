# gui.impl.lobby.crew.crew_sounds runtime API

- Module: gui.impl.lobby.crew.crew_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:37Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CREW_SOUND_OVERLAY_SPACE", 
    "CREW_SOUND_SPACE", 
    "CommonSoundSpaceSettings", 
    "SOUNDS"
  ]
}

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER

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

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.crew.crew_sounds.CREW_SOUND_OVERLAY_SPACE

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

### gui.impl.lobby.crew.crew_sounds.CREW_SOUND_SPACE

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

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings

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

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.crew_sounds.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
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

- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.crew_sounds.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.crew_sounds — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:25Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
