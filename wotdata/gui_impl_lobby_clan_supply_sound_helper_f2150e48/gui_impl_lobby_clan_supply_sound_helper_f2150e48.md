# gui.impl.lobby.clan_supply.sound_helper runtime API

- Module: gui.impl.lobby.clan_supply.sound_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:13Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.sound_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "SOUNDS", 
    "getInfoPageSoundSpace", 
    "getMainSoundSpace"
  ]
}

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER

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

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER", 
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

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER", 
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

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER", 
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

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER", 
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

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER", 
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

### gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER", 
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

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings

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

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings", 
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

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings"
}

### gui.impl.lobby.clan_supply.sound_helper.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ENTER_EVENT", 
    "EXIT_EVENT", 
    "STATE_HANGAR_FILTERED", 
    "STATE_HANGAR_FILTERED_OFF", 
    "STATE_HANGAR_FILTERED_ON", 
    "STATE_HANGAR_PLACE", 
    "STATE_HANGAR_PLACE_CLANS", 
    "STATE_HP_CLANS_INSIDE", 
    "STATE_HP_CLANS_INSIDE_MAIN", 
    "STATE_HP_CLANS_INSIDE_SUPPLY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.sound_helper.getInfoPageSoundSpace

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/sound_helper.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.sound_helper.getMainSoundSpace

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/sound_helper.py", 
    "first_line": 18, 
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

- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.clan_supply.sound_helper.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.clan_supply.sound_helper.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:13Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
