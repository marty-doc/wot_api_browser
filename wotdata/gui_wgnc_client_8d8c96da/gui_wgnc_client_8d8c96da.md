# gui.wgnc.client runtime API

- Module: gui.wgnc.client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:09Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.wgnc.client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.client.ClientLogic"
}

### gui.wgnc.client.ClosePollWindowFromPopUp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.client.ClosePollWindowFromPopUp"
}

### gui.wgnc.client.WGNC_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

- 2026-12-13T12:31:09Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
