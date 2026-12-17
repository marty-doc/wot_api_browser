# items.components.sound_components runtime API

- Module: items.components.sound_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:13Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### items.components.sound_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HullAimingSound", 
    "ReflectionMetaclass", 
    "SoundPair", 
    "SoundSiegeModeStateChange", 
    "StatedSounds", 
    "WWTripleSoundConfig", 
    "absolute_import", 
    "namedtuple", 
    "reflectedNamedTuple", 
    "with_metaclass"
  ]
}

### items.components.sound_components.HullAimingSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HullAimingSound(lodDist, angleLimitValue, sounds)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "angleLimitValue", 
    "lodDist", 
    "sounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.sound_components.HullAimingSound._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.HullAimingSound", 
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

### items.components.sound_components.HullAimingSound._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HullAimingSound object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.sound_components.HullAimingSound", 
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

### items.components.sound_components.HullAimingSound._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HullAimingSound object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.sound_components.HullAimingSound", 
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

### items.components.sound_components.HullAimingSound.angleLimitValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.HullAimingSound"
}

### items.components.sound_components.HullAimingSound.lodDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.HullAimingSound"
}

### items.components.sound_components.HullAimingSound.sounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.HullAimingSound"
}

### items.components.sound_components.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.sound_components.SoundPair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SoundPair(PC, NPC)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NPC", 
    "PC", 
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.sound_components.SoundPair.NPC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundPair"
}

### items.components.sound_components.SoundPair.PC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundPair"
}

### items.components.sound_components.SoundPair._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.SoundPair", 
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

### items.components.sound_components.SoundPair._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SoundPair object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.sound_components.SoundPair", 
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

### items.components.sound_components.SoundPair._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SoundPair object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.sound_components.SoundPair", 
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

### items.components.sound_components.SoundSiegeModeStateChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SoundSiegeModeStateChange(on, off, npcOn, npcOff, isEngine, trigger, unavailable)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isEngine", 
    "npcOff", 
    "npcOn", 
    "off", 
    "on", 
    "trigger", 
    "unavailable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.sound_components.SoundSiegeModeStateChange._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange", 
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

### items.components.sound_components.SoundSiegeModeStateChange._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SoundSiegeModeStateChange object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange", 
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

### items.components.sound_components.SoundSiegeModeStateChange._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SoundSiegeModeStateChange object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange", 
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

### items.components.sound_components.SoundSiegeModeStateChange.isEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.SoundSiegeModeStateChange.npcOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.SoundSiegeModeStateChange.npcOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.SoundSiegeModeStateChange.off

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.SoundSiegeModeStateChange.on

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.SoundSiegeModeStateChange.trigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.SoundSiegeModeStateChange.unavailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

### items.components.sound_components.StatedSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StatedSounds(state, underLimitSounds, overLimitSounds)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "overLimitSounds", 
    "state", 
    "underLimitSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.sound_components.StatedSounds._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.StatedSounds", 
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

### items.components.sound_components.StatedSounds._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StatedSounds object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.sound_components.StatedSounds", 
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

### items.components.sound_components.StatedSounds._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StatedSounds object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.sound_components.StatedSounds", 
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

### items.components.sound_components.StatedSounds.overLimitSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.StatedSounds"
}

### items.components.sound_components.StatedSounds.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.StatedSounds"
}

### items.components.sound_components.StatedSounds.underLimitSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.StatedSounds"
}

### items.components.sound_components.WWTripleSoundConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_WWTripleSoundConfig__eventNames", 
    "_configure", 
    "getEvents", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.sound_components.WWTripleSoundConfig._configure

- Kind: method
- Signature: (self, wwsound, wwsoundPC, wwsoundNPC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.WWTripleSoundConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "wwsound", 
      "wwsoundPC", 
      "wwsoundNPC"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/sound_components.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.sound_components.WWTripleSoundConfig.getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.WWTripleSoundConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/sound_components.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.sound_components.WWTripleSoundConfig.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.sound_components.WWTripleSoundConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/sound_components.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.sound_components.namedtuple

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

### items.components.sound_components.reflectedNamedTuple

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

### items.components.sound_components.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.sound_components.HullAimingSound — DECLARES_METHOD → items.components.sound_components.HullAimingSound._asdict (Runtime class dictionary)
- items.components.sound_components.HullAimingSound — DECLARES_METHOD → items.components.sound_components.HullAimingSound._make (Runtime class dictionary)
- items.components.sound_components.HullAimingSound — DECLARES_METHOD → items.components.sound_components.HullAimingSound._replace (Runtime class dictionary)
- items.components.sound_components.HullAimingSound — DECLARES_PROPERTY → items.components.sound_components.HullAimingSound.angleLimitValue (Runtime property descriptor)
- items.components.sound_components.HullAimingSound — DECLARES_PROPERTY → items.components.sound_components.HullAimingSound.lodDist (Runtime property descriptor)
- items.components.sound_components.HullAimingSound — DECLARES_PROPERTY → items.components.sound_components.HullAimingSound.sounds (Runtime property descriptor)
- items.components.sound_components.HullAimingSound — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.sound_components.SoundPair — DECLARES_METHOD → items.components.sound_components.SoundPair._asdict (Runtime class dictionary)
- items.components.sound_components.SoundPair — DECLARES_METHOD → items.components.sound_components.SoundPair._make (Runtime class dictionary)
- items.components.sound_components.SoundPair — DECLARES_METHOD → items.components.sound_components.SoundPair._replace (Runtime class dictionary)
- items.components.sound_components.SoundPair — DECLARES_PROPERTY → items.components.sound_components.SoundPair.NPC (Runtime property descriptor)
- items.components.sound_components.SoundPair — DECLARES_PROPERTY → items.components.sound_components.SoundPair.PC (Runtime property descriptor)
- items.components.sound_components.SoundPair — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_METHOD → items.components.sound_components.SoundSiegeModeStateChange._asdict (Runtime class dictionary)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_METHOD → items.components.sound_components.SoundSiegeModeStateChange._make (Runtime class dictionary)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_METHOD → items.components.sound_components.SoundSiegeModeStateChange._replace (Runtime class dictionary)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.isEngine (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.npcOff (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.npcOn (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.off (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.on (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.trigger (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — DECLARES_PROPERTY → items.components.sound_components.SoundSiegeModeStateChange.unavailable (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.StatedSounds — DECLARES_METHOD → items.components.sound_components.StatedSounds._asdict (Runtime class dictionary)
- items.components.sound_components.StatedSounds — DECLARES_METHOD → items.components.sound_components.StatedSounds._make (Runtime class dictionary)
- items.components.sound_components.StatedSounds — DECLARES_METHOD → items.components.sound_components.StatedSounds._replace (Runtime class dictionary)
- items.components.sound_components.StatedSounds — DECLARES_PROPERTY → items.components.sound_components.StatedSounds.overLimitSounds (Runtime property descriptor)
- items.components.sound_components.StatedSounds — DECLARES_PROPERTY → items.components.sound_components.StatedSounds.state (Runtime property descriptor)
- items.components.sound_components.StatedSounds — DECLARES_PROPERTY → items.components.sound_components.StatedSounds.underLimitSounds (Runtime property descriptor)
- items.components.sound_components.StatedSounds — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.WWTripleSoundConfig — DECLARES_METHOD → items.components.sound_components.WWTripleSoundConfig._configure (Runtime class dictionary)
- items.components.sound_components.WWTripleSoundConfig — DECLARES_METHOD → items.components.sound_components.WWTripleSoundConfig.getEvents (Runtime class dictionary)
- items.components.sound_components.WWTripleSoundConfig — DECLARES_METHOD → items.components.sound_components.WWTripleSoundConfig.isEmpty (Runtime class dictionary)
- items.components.sound_components.WWTripleSoundConfig — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:13Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 36 relationships.
