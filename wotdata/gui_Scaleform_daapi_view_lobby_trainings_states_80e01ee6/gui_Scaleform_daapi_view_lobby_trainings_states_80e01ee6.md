# gui.Scaleform.daapi.view.lobby.trainings.states runtime API

- Module: gui.Scaleform.daapi.view.lobby.trainings.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:07Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trainings.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "LobbyStateDescription", 
    "PREBATTLE_ALIASES", 
    "R", 
    "SFViewLobbyState", 
    "SetPlayerStateCtx", 
    "SubScopeSubLayerState", 
    "TrainingEntity", 
    "TrainingListState", 
    "TrainingRoomState", 
    "ViewKey", 
    "absolute_import", 
    "backport", 
    "prbEntityProperty", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__enterTrainingRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onPlayerReady

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateTrainingLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__validateStatus

- Kind: method
- Signature: (self, resetResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._validateStatusIfModeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaVoip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeUserObserverStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getRosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getTeamLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.hasGUIPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPropertyUpdated

- Kind: method
- Signature: (self, propertyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "prbEntity"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.states.registerTransitions

- Kind: function
- Signature: (machine)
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

- gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.assign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.showGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:07Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 56 relationships.
