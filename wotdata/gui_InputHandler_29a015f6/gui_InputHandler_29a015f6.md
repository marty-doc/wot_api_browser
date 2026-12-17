# gui.InputHandler runtime API

- Module: gui.InputHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:20Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.InputHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Event", 
    "_InputHandler", 
    "absolute_import", 
    "g_instance"
  ]
}

### gui.InputHandler._InputHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent", 
    "onKeyDown", 
    "onKeyUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.InputHandler._InputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.InputHandler._InputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/InputHandler.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.InputHandler.g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "onKeyUp", 
      "type": "Event.Event"
    }, 
    {
      "name": "onKeyDown", 
      "type": "Event.Event"
    }
  ], 
  "class": "gui.InputHandler._InputHandler"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.InputHandler._InputHandler — DECLARES_METHOD → gui.InputHandler._InputHandler.handleKeyEvent (Runtime class dictionary)
- gui.InputHandler._InputHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.InputHandler — EXPOSES_RUNTIME_INSTANCE → gui.InputHandler._InputHandler (Instance found in module global namespace)
- gui.InputHandler — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:20Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
