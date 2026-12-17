# gui.event_boards.settings runtime API

- Module: gui.event_boards.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:08Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.event_boards.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventBoardSettings", 
    "_settings", 
    "expandGroup", 
    "isGroupMinimized"
  ]
}

### gui.event_boards.settings._EventBoardSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isGroupMinimized", 
    "updateExpanded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.settings._EventBoardSettings.isGroupMinimized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.settings._EventBoardSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/settings.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.settings._EventBoardSettings.updateExpanded

- Kind: method
- Signature: (self, event, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.settings._EventBoardSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/settings.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.settings._settings

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_EventBoardSettings__minimized", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.event_boards.settings._EventBoardSettings"
}

### gui.event_boards.settings.expandGroup

- Kind: function
- Signature: (event, isExpanded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "isExpanded"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/settings.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.settings.isGroupMinimized

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/settings.py", 
    "first_line": 25, 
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

- gui.event_boards.settings._EventBoardSettings — DECLARES_METHOD → gui.event_boards.settings._EventBoardSettings.isGroupMinimized (Runtime class dictionary)
- gui.event_boards.settings._EventBoardSettings — DECLARES_METHOD → gui.event_boards.settings._EventBoardSettings.updateExpanded (Runtime class dictionary)
- gui.event_boards.settings._EventBoardSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.settings — EXPOSES_RUNTIME_INSTANCE → gui.event_boards.settings._EventBoardSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:08Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 4 relationships.
