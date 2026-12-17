# fun_random.gui.feature.fun_sounds runtime API

- Module: fun_random.gui.feature.fun_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:21Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.fun_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "FUN_BATTLE_RESULTS_SOUND_SPACE", 
    "FUN_PROGRESSION_SOUND_SPACE", 
    "FUN_REWARD_SCREEN_SOUND_SPACE", 
    "FUN_TIER_LIST_SOUND_SPACE", 
    "FunSounds", 
    "absolute_import"
  ]
}

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER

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

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CONST_CONTAINER", 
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

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CONST_CONTAINER", 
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

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CONST_CONTAINER", 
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

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CONST_CONTAINER", 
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

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CONST_CONTAINER", 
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

### fun_random.gui.feature.fun_sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CONST_CONTAINER", 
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

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings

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

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings", 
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

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings", 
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

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings", 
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

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings"
}

### fun_random.gui.feature.fun_sounds.FUN_BATTLE_RESULTS_SOUND_SPACE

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

### fun_random.gui.feature.fun_sounds.FUN_PROGRESSION_SOUND_SPACE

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

### fun_random.gui.feature.fun_sounds.FUN_REWARD_SCREEN_SOUND_SPACE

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

### fun_random.gui.feature.fun_sounds.FUN_TIER_LIST_SOUND_SPACE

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

### fun_random.gui.feature.fun_sounds.FunSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_RESULTS_ENTER_EVENT", 
    "BATTLE_RESULTS_SPACE_NAME", 
    "GAMEPLACE_BATTLE_RESULTS_STATE", 
    "GAMEPLACE_HANGAR_STATE", 
    "GAMEPLACE_STATE", 
    "HANGAR_PLACE_STATE", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_STATE", 
    "OVERLAY_HANGAR_STATE_OFF", 
    "OVERLAY_HANGAR_STATE_ON", 
    "PROGRESSION_ENTER_EVENT", 
    "PROGRESSION_EXIT_EVENT", 
    "PROGRESSION_SPACE_NAME", 
    "REWARDS_SCREEN_GENERAL", 
    "REWARDS_SPACE_NAME", 
    "TIER_LIST_ENTER", 
    "TIER_LIST_EXIT", 
    "TIER_LIST_SPACE_NAME"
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

- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- fun_random.gui.feature.fun_sounds.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.feature.fun_sounds.FunSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.feature.fun_sounds — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:21Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
