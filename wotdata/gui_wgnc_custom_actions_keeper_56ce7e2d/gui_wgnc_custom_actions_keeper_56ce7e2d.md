# gui.wgnc.custom_actions_keeper runtime API

- Module: gui.wgnc.custom_actions_keeper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:09Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.wgnc.custom_actions_keeper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CustomActionsKeeper"
  ]
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper"
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.invoke

- Kind: method
- Signature: (cls, actor, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper"
}

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.registerAction

- Kind: method
- Signature: (cls, actionId, actionHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper"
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

- 2026-12-13T12:31:09Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
