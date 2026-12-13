# holiday_ops.gui.impl.lobby.observers runtime API

- Module: holiday_ops.gui.impl.lobby.observers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:07Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.observers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseStateObserver", 
    "Event", 
    "HolidayOpsObjectStateObserver", 
    "HolidayOpsObserver", 
    "HolidayOpsState", 
    "absolute_import", 
    "getMainMenuName", 
    "typing", 
    "visitor"
  ]
}

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onEnterState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onExitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._switchCameraToTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.observers.getMainMenuName

- Kind: function
- Signature: (stateID)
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

- holiday_ops.gui.impl.lobby.observers.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.observers — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.observers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:07Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 29 relationships.
