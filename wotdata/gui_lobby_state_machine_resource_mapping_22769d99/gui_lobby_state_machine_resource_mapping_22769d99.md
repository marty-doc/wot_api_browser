# gui.lobby_state_machine.resource_mapping runtime API

- Module: gui.lobby_state_machine.resource_mapping
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:21Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.resource_mapping

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "LobbyState", 
    "_RESOURCE_LAYOUT_TO_STATE_ID_MAPPING", 
    "_STATE_ID_TO_RESOURCE_ID_MAPPING", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "logging", 
    "mappedToResourceId", 
    "resIdToStateId", 
    "resLayoutToStateId", 
    "stateIdToResId", 
    "stateIdToResLayout", 
    "typing"
  ]
}

### gui.lobby_state_machine.resource_mapping.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

### gui.lobby_state_machine.resource_mapping._logger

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

### gui.lobby_state_machine.resource_mapping.mappedToResourceId

- Kind: function
- Signature: (resourceAccessor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.resource_mapping.resIdToStateId

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.resource_mapping.resLayoutToStateId

- Kind: function
- Signature: (resLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.resource_mapping.stateIdToResId

- Kind: function
- Signature: (stateId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.resource_mapping.stateIdToResLayout

- Kind: function
- Signature: (stateId)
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

- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.resource_mapping.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.resource_mapping — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.resource_mapping — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.lobby_state_machine.resource_mapping — IMPORTS → logging (Runtime module namespace reference)
- gui.lobby_state_machine.resource_mapping — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:21Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 25 relationships.
