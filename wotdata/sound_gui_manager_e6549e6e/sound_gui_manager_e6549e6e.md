# sound_gui_manager runtime API

- Module: sound_gui_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:41Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### sound_gui_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CommonSoundSpaceSettings", 
    "ViewSoundExtension", 
    "absolute_import", 
    "namedtuple"
  ]
}

### sound_gui_manager.CommonSoundSpaceSettings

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

### sound_gui_manager.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings", 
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

### sound_gui_manager.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings", 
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

### sound_gui_manager.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings", 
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

### sound_gui_manager.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### sound_gui_manager.ViewSoundExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### sound_gui_manager.ViewSoundExtension.destroySoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sound_gui_manager.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sound_gui_manager.ViewSoundExtension.initSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sound_gui_manager.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sound_gui_manager.ViewSoundExtension.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "sound_gui_manager.ViewSoundExtension"
}

### sound_gui_manager.ViewSoundExtension.startSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sound_gui_manager.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sound_gui_manager.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_METHOD → sound_gui_manager.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_METHOD → sound_gui_manager.CommonSoundSpaceSettings._make (Runtime class dictionary)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_METHOD → sound_gui_manager.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.name (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → sound_gui_manager.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- sound_gui_manager.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- sound_gui_manager.ViewSoundExtension — DECLARES_METHOD → sound_gui_manager.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- sound_gui_manager.ViewSoundExtension — DECLARES_METHOD → sound_gui_manager.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- sound_gui_manager.ViewSoundExtension — DECLARES_METHOD → sound_gui_manager.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- sound_gui_manager.ViewSoundExtension — DECLARES_PROPERTY → sound_gui_manager.ViewSoundExtension.soundManager (Runtime property descriptor)
- sound_gui_manager.ViewSoundExtension — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:41Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
