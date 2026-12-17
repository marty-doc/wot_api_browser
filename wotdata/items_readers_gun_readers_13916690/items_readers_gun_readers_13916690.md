# items.readers.gun_readers runtime API

- Module: items.readers.gun_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:29Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### items.readers.gun_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IS_EDITOR", 
    "Optional", 
    "ResMgr", 
    "Stun", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "gun_components", 
    "readRecoilEffect", 
    "readStunParams", 
    "shared_readers", 
    "stunConfig"
  ]
}

### items.readers.gun_readers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.gun_readers.Stun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "damageDurationCoeff", 
    "damageEffectCoeff", 
    "guaranteedStunDuration", 
    "guaranteedStunEffect", 
    "stunDuration", 
    "stunFactor", 
    "stunRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.gun_readers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.gun_readers.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.gun_readers.readRecoilEffect

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/gun_readers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.gun_readers.readStunParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "section", 
      "xmlCtx", 
      "useDefaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/readers/gun_readers.py", 
    "first_line": 59, 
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

- items.readers.gun_readers.Stun — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.gun_readers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.gun_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.gun_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.gun_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.gun_readers — IMPORTS → items.components.gun_components (Runtime module namespace reference)
- items.readers.gun_readers — IMPORTS → items.readers.shared_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:29Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
