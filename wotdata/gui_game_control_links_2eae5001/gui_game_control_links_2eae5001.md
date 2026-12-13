# gui.game_control.links runtime API

- Module: gui.game_control.links
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:04Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.game_control.links

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "LOG_ERROR", 
    "URLMacros", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "macroses", 
    "re"
  ]
}

### gui.game_control.links.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.links.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.links.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links.URLMacros"
}

### gui.game_control.links.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links.URLMacros"
}

### gui.game_control.links.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links.URLMacros"
}

### gui.game_control.links.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links.URLMacros"
}

### gui.game_control.links.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links.URLMacros"
}

### gui.game_control.links.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.links.adisp_process

- Kind: function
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

- gui.game_control.links.URLMacros — DECLARES_METHOD → gui.game_control.links.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.links.URLMacros — DECLARES_METHOD → gui.game_control.links.URLMacros._replace (Runtime class dictionary)
- gui.game_control.links.URLMacros — DECLARES_METHOD → gui.game_control.links.URLMacros.clear (Runtime class dictionary)
- gui.game_control.links.URLMacros — DECLARES_METHOD → gui.game_control.links.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.links.URLMacros — DECLARES_METHOD → gui.game_control.links.URLMacros.parse (Runtime class dictionary)
- gui.game_control.links.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.links — IMPORTS → gui.macroses (Runtime module namespace reference)
- gui.game_control.links — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:48Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
