# gui.impl.backport.backport_r runtime API

- Module: gui.impl.backport.backport_r
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:29Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.backport.backport_r

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "_logger", 
    "absolute_import", 
    "image", 
    "layout", 
    "logging", 
    "msgid", 
    "ntext", 
    "sound", 
    "text", 
    "traceback", 
    "typing", 
    "wulf"
  ]
}

### gui.impl.backport.backport_r.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.backport.backport_r._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.backport.backport_r.image

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_r.layout

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_r.msgid

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_r.ntext

- Kind: function
- Signature: (resId, n, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_r.sound

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_r.text

- Kind: function
- Signature: (resId, *args, **kwargs)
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

- gui.impl.backport.backport_r — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.backport.backport_r — IMPORTS → frameworks.wulf (Runtime module namespace reference)
- gui.impl.backport.backport_r — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.backport.backport_r — IMPORTS → traceback (Runtime module namespace reference)
- gui.impl.backport.backport_r — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:29Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 5 relationships.
