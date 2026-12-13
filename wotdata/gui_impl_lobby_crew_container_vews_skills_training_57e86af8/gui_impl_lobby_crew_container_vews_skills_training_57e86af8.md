# gui.impl.lobby.crew.container_vews.skills_training runtime API

- Module: gui.impl.lobby.crew.container_vews.skills_training
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:03Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.skills_training

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_logger", 
    "components", 
    "context", 
    "controller", 
    "events", 
    "getPersonalFileView", 
    "loadSortingOrderType", 
    "logging", 
    "saveSortingOrderType", 
    "skills_training_view", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.crew.container_vews.skills_training.getPersonalFileView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.skills_training.loadSortingOrderType

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.skills_training.saveSortingOrderType

- Kind: function
- Signature: (sortingType)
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

- gui.impl.lobby.crew.container_vews.skills_training — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → gui.impl.lobby.crew.container_vews.skills_training.components (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → gui.impl.lobby.crew.container_vews.skills_training.context (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → gui.impl.lobby.crew.container_vews.skills_training.controller (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → gui.impl.lobby.crew.container_vews.skills_training.events (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → gui.impl.lobby.crew.container_vews.skills_training.skills_training_view (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.skills_training — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:03Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 8 relationships.
