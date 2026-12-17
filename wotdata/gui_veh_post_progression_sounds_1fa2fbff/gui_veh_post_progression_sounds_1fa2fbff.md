# gui.veh_post_progression.sounds runtime API

- Module: gui.veh_post_progression.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:41Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "PP_VIEW_SOUND_SPACE", 
    "Sounds", 
    "WWISE", 
    "playSound"
  ]
}

### gui.veh_post_progression.sounds.CONST_CONTAINER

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

### gui.veh_post_progression.sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CONST_CONTAINER", 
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

### gui.veh_post_progression.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CONST_CONTAINER", 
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

### gui.veh_post_progression.sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CONST_CONTAINER", 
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

### gui.veh_post_progression.sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CONST_CONTAINER", 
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

### gui.veh_post_progression.sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CONST_CONTAINER", 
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

### gui.veh_post_progression.sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CONST_CONTAINER", 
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

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings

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

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings", 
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

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings", 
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

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings", 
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

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.sounds.CommonSoundSpaceSettings"
}

### gui.veh_post_progression.sounds.PP_VIEW_SOUND_SPACE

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

### gui.veh_post_progression.sounds.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.veh_post_progression.sounds.playSound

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
    "filename": "scripts/client/gui/veh_post_progression/sounds.py", 
    "first_line": 7, 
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

- gui.veh_post_progression.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.veh_post_progression.sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.veh_post_progression.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.veh_post_progression.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.veh_post_progression.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.veh_post_progression.sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.veh_post_progression.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.veh_post_progression.sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.veh_post_progression.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.veh_post_progression.sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.veh_post_progression.sounds.CONST_CONTAINER — DECLARES_METHOD → gui.veh_post_progression.sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.veh_post_progression.sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.veh_post_progression.sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.veh_post_progression.sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_METHOD → gui.veh_post_progression.sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.veh_post_progression.sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.veh_post_progression.sounds.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.veh_post_progression.sounds.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.sounds — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.veh_post_progression.sounds — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:41Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
