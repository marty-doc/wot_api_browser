# gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:24Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EpicBattleTrainingRoomMeta", 
    "TrainingRoomBase"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onChangeTeamLane", 
    "onSwapTeamLane"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onChangeTeamLane

- Kind: method
- Signature: (self, accID, team, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "accID", 
      "team", 
      "lane"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicBattleTrainingRoomMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onSwapTeamLane

- Kind: method
- Signature: (self, fromTeam, fromLane, toTeam, toLane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "fromTeam", 
      "fromLane", 
      "toTeam", 
      "toLane"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicBattleTrainingRoomMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingRoomBase__battleTypeIcon", 
    "_TrainingRoomBase__changeTrainingRoomSettings", 
    "_TrainingRoomBase__currentPlayerEntered", 
    "_TrainingRoomBase__doStartTraining", 
    "_TrainingRoomBase__getAdditionalInfo", 
    "_TrainingRoomBase__getCreatorFromRosters", 
    "_TrainingRoomBase__getErrorClientMessageData", 
    "_TrainingRoomBase__getMaxPlayersInTeam", 
    "_TrainingRoomBase__getPlayersMaxCount", 
    "_TrainingRoomBase__isActorAssigned", 
    "_TrainingRoomBase__me_onUserActionReceived", 
    "_TrainingRoomBase__showSettings", 
    "_TrainingRoomBase__swapTeamsInMinimap", 
    "_TrainingRoomBase__trainingArenaGuiType", 
    "_addListeners", 
    "_closeWindow", 
    "_closeWindows", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_isObserverModeEnabled", 
    "_makeAccountsData", 
    "_populate", 
    "_removeListeners", 
    "_showActionErrorMessage", 
    "_showRosters", 
    "_updateStartButton", 
    "_updateTrainingRoom", 
    "bwProto", 
    "canAssignToTeam", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canDestroyRoom", 
    "canSendInvite", 
    "canStartBattle", 
    "changeTeam", 
    "closeTrainingRoom", 
    "getPlayerTeam", 
    "itemsCache", 
    "lobbyContext", 
    "onEscape", 
    "onFocusIn", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived", 
    "onTryClosing", 
    "onWindowMinimize", 
    "selectCommonVoiceChat", 
    "selectObserver", 
    "showPrebattleInvitationsForm", 
    "showTrainingSettings", 
    "startTraining", 
    "statsCollector", 
    "swapTeams", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__battleTypeIcon

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__doStartTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData

- Kind: method
- Signature: (self, errorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__isActorAssigned

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__showSettings

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindow

- Kind: method
- Signature: (self, windowAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._isObserverModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._makeAccountsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accounts", 
      "rLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showActionErrorMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showRosters

- Kind: method
- Signature: (self, entity, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateStartButton

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateTrainingRoom

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canAssignToTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canDestroyRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.changeTeam

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.closeTrainingRoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.getPlayerTeam

- Kind: method
- Signature: (self, accID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onSettingUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectCommonVoiceChat

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectObserver

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showPrebattleInvitationsForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showTrainingSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.startTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.swapTeams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onChangeTeamLane (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onSwapTeamLane (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta — INHERITS → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__battleTypeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__doStartTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__isActorAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__showSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._isObserverModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateStartButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — INHERITS → gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:24Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 58 relationships.
