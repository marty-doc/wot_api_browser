# items.readers.sound_readers runtime API

- Module: items.readers.sound_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### items.readers.sound_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "ResMgr", 
    "SoftException", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "intern", 
    "math", 
    "readHullAimingSound", 
    "readSoundSiegeModeStateChange", 
    "readWWTripleSoundConfig", 
    "shared_readers", 
    "sound_components", 
    "typing"
  ]
}

### items.readers.sound_readers.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.sound_readers.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.sound_readers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.readers.sound_readers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### items.readers.sound_readers.readHullAimingSound

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.sound_readers.readSoundSiegeModeStateChange

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.sound_readers.readWWTripleSoundConfig

- Kind: function
- Signature: (section)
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

- items.readers.sound_readers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.readers.sound_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.sound_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.sound_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.sound_readers — IMPORTS → items.components.sound_components (Runtime module namespace reference)
- items.readers.sound_readers — IMPORTS → items.readers.shared_readers (Runtime module namespace reference)
- items.readers.sound_readers — IMPORTS → math (Runtime module namespace reference)
- items.readers.sound_readers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
