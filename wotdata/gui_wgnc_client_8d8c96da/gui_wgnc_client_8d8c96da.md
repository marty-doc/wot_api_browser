# gui.wgnc.client runtime API

- Module: gui.wgnc.client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:39Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.wgnc.client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ClientLogic", 
    "ClosePollWindowFromPopUp", 
    "WGNC_GUI_TYPE"
  ]
}

### gui.wgnc.client.ClientLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_seq", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.client.ClientLogic.process

- Kind: method
- Signature: (self, actor, notID, actions, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.client.ClientLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "actor", 
      "notID", 
      "actions", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/client.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.client.ClosePollWindowFromPopUp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_target", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.client.ClosePollWindowFromPopUp.process

- Kind: method
- Signature: (self, actor, notID, actions, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.client.ClosePollWindowFromPopUp", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "actor", 
      "notID", 
      "actions", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/client.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.client.WGNC_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgnc.client.ClientLogic — DECLARES_METHOD → gui.wgnc.client.ClientLogic.process (Runtime class dictionary)
- gui.wgnc.client.ClientLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.client.ClosePollWindowFromPopUp — DECLARES_METHOD → gui.wgnc.client.ClosePollWindowFromPopUp.process (Runtime class dictionary)
- gui.wgnc.client.ClosePollWindowFromPopUp — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.client.WGNC_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:39Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
