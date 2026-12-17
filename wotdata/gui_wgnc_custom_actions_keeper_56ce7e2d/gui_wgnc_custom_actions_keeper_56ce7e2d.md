# gui.wgnc.custom_actions_keeper runtime API

- Module: gui.wgnc.custom_actions_keeper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:41Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.wgnc.custom_actions_keeper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CustomActionsKeeper"
  ]
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CustomActionsKeeper__actions", 
    "getAction", 
    "invoke", 
    "registerAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.getAction

- Kind: method
- Signature: (cls, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "actionId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/custom_actions_keeper.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.invoke

- Kind: method
- Signature: (cls, actor, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "actor"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/custom_actions_keeper.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.registerAction

- Kind: method
- Signature: (cls, actionId, actionHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "actionId", 
      "actionHandler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/custom_actions_keeper.py", 
    "first_line": 5, 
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

- gui.wgnc.custom_actions_keeper.CustomActionsKeeper — DECLARES_METHOD → gui.wgnc.custom_actions_keeper.CustomActionsKeeper.getAction (Runtime class dictionary)
- gui.wgnc.custom_actions_keeper.CustomActionsKeeper — DECLARES_METHOD → gui.wgnc.custom_actions_keeper.CustomActionsKeeper.invoke (Runtime class dictionary)
- gui.wgnc.custom_actions_keeper.CustomActionsKeeper — DECLARES_METHOD → gui.wgnc.custom_actions_keeper.CustomActionsKeeper.registerAction (Runtime class dictionary)
- gui.wgnc.custom_actions_keeper.CustomActionsKeeper — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:41Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
