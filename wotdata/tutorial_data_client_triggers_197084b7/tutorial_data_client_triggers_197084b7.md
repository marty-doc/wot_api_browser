# tutorial.data.client_triggers runtime API

- Module: tutorial.data.client_triggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:44Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### tutorial.data.client_triggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ClientTriggers", 
    "TUTORIAL_TRIGGER_TYPES", 
    "_COMPONENT_STATE_TRIGGERS", 
    "_ComponentState", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "viewitems"
  ]
}

### tutorial.data.client_triggers.ClientTriggers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addActiveHint", 
    "checkState", 
    "clear", 
    "getNeededStates", 
    "getNeededTriggersForComponent", 
    "isStateChanged", 
    "removeActiveHint", 
    "removeActiveHints", 
    "setStates", 
    "updateRealState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.client_triggers.ClientTriggers.addActiveHint

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.checkState

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.getNeededStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.getNeededTriggersForComponent

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.isStateChanged

- Kind: method
- Signature: (self, itemID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.removeActiveHint

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.removeActiveHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.setStates

- Kind: method
- Signature: (self, hints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.ClientTriggers.updateRealState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemID", 
      "state", 
      "newStateValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers.TUTORIAL_TRIGGER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.client_triggers._ComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getActualState", 
    "isStateChanged", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.client_triggers._ComponentState.getActualState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers._ComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers._ComponentState.isStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers._ComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers._ComponentState.updateState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.client_triggers._ComponentState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/client_triggers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.client_triggers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### tutorial.data.client_triggers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.addActiveHint (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.checkState (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.clear (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.getNeededStates (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.getNeededTriggersForComponent (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.isStateChanged (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.removeActiveHint (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.removeActiveHints (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.setStates (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — DECLARES_METHOD → tutorial.data.client_triggers.ClientTriggers.updateRealState (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.client_triggers.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.client_triggers._ComponentState — DECLARES_METHOD → tutorial.data.client_triggers._ComponentState.getActualState (Runtime class dictionary)
- tutorial.data.client_triggers._ComponentState — DECLARES_METHOD → tutorial.data.client_triggers._ComponentState.isStateChanged (Runtime class dictionary)
- tutorial.data.client_triggers._ComponentState — DECLARES_METHOD → tutorial.data.client_triggers._ComponentState.updateState (Runtime class dictionary)
- tutorial.data.client_triggers._ComponentState — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.client_triggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.data.client_triggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:44Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
