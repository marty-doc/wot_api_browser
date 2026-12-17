# gui.lobby_ctx_listener runtime API

- Module: gui.lobby_ctx_listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:28Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.lobby_ctx_listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LobbyContextChangeListener", 
    "_CHANGE_NOTIFIERS", 
    "_getValueFromPath", 
    "absolute_import"
  ]
}

### gui.lobby_ctx_listener.LobbyContextChangeListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LobbyContextChangeListener__notifiers", 
    "_LobbyContextChangeListener__proxy", 
    "addNotifier", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_ctx_listener.LobbyContextChangeListener.addNotifier

- Kind: method
- Signature: (self, notifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_ctx_listener.LobbyContextChangeListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_ctx_listener.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_ctx_listener.LobbyContextChangeListener.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_ctx_listener.LobbyContextChangeListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_ctx_listener.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_ctx_listener._getValueFromPath

- Kind: function
- Signature: (path, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "path", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_ctx_listener.py", 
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

- gui.lobby_ctx_listener.LobbyContextChangeListener — DECLARES_METHOD → gui.lobby_ctx_listener.LobbyContextChangeListener.addNotifier (Runtime class dictionary)
- gui.lobby_ctx_listener.LobbyContextChangeListener — DECLARES_METHOD → gui.lobby_ctx_listener.LobbyContextChangeListener.update (Runtime class dictionary)
- gui.lobby_ctx_listener.LobbyContextChangeListener — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:28Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
