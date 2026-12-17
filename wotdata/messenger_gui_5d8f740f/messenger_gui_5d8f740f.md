# messenger.gui runtime API

- Module: messenger.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:15Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### messenger.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MESSENGER_SCOPE", 
    "Scaleform", 
    "absolute_import", 
    "entry_decorator", 
    "events_dispatcher", 
    "gameface", 
    "interfaces", 
    "setGUIEntries"
  ]
}

### messenger.gui.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.setGUIEntries

- Kind: function
- Signature: (decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/__init__.py", 
    "first_line": 6, 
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

- messenger.gui.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui — IMPORTS → messenger.gui.Scaleform (Runtime module namespace reference)
- messenger.gui — IMPORTS → messenger.gui.entry_decorator (Runtime module namespace reference)
- messenger.gui — IMPORTS → messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui — IMPORTS → messenger.gui.gameface (Runtime module namespace reference)
- messenger.gui — IMPORTS → messenger.gui.interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:15Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 6 relationships.
