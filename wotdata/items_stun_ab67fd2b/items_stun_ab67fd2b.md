# items.stun runtime API

- Module: items.stun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:49Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### items.stun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ResMgr", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_validateValue1inf", 
    "_xml", 
    "absolute_import", 
    "g_cfg", 
    "init", 
    "readConfig"
  ]
}

### items.stun.SoftException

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

### items.stun._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.stun._validateValue1inf

- Kind: function
- Signature: (keyName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.stun.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.stun.readConfig

- Kind: function
- Signature: ()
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

- items.stun.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.stun — IMPORTS → ResMgr (Runtime module namespace reference)
- items.stun — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:49Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.
