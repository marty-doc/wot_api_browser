# items.writers.sound_writers runtime API

- Module: items.writers.sound_writers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:51Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### items.writers.sound_writers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "math", 
    "shared_writers", 
    "sound_components", 
    "writeHullAimingSound", 
    "writeWWTripleSoundConfig"
  ]
}

### items.writers.sound_writers.writeHullAimingSound

- Kind: function
- Signature: (hullAimingSound, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "hullAimingSound", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/sound_writers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.sound_writers.writeWWTripleSoundConfig

- Kind: function
- Signature: (soundConfig, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "soundConfig", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/sound_writers.py", 
    "first_line": 11, 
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

- items.writers.sound_writers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.writers.sound_writers — IMPORTS → items._xml (Runtime module namespace reference)
- items.writers.sound_writers — IMPORTS → items.components.sound_components (Runtime module namespace reference)
- items.writers.sound_writers — IMPORTS → items.writers.shared_writers (Runtime module namespace reference)
- items.writers.sound_writers — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:51Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 5 relationships.
