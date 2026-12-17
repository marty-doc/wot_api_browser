# gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:47Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BattleSessionWindowMeta", 
    "PrebattleWindow"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "as_setClassesLimitsS", 
    "as_setCommonLimitsS", 
    "as_setFiltersS", 
    "as_setInfoS", 
    "as_setNationsLimitsS", 
    "as_setPlayersCountTextS", 
    "as_setStartTimeS", 
    "as_setTotalPlayersCountS", 
    "as_setWinnerIfDrawS", 
    "canMoveToAssigned", 
    "canMoveToUnassigned", 
    "onCantMoveS", 
    "requestToAssignMember", 
    "requestToUnassignMember", 
    "setSelectedFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setClassesLimitsS

- Kind: method
- Signature: (self, vehicleLevels, classesLimitsAreIdentical)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleLevels", 
      "classesLimitsAreIdentical"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setCommonLimitsS

- Kind: method
- Signature: (self, teamLevel, maxPlayers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamLevel", 
      "maxPlayers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setFiltersS

- Kind: method
- Signature: (self, data, selectedIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "selectedIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setInfoS

- Kind: method
- Signature: (self, isTurnamentBattle, wins, map, firstTeam, secondTeam, count, description, comment, unitLetter, vehicleLevel, teamIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "isTurnamentBattle", 
      "wins", 
      "map", 
      "firstTeam", 
      "secondTeam", 
      "count", 
      "description", 
      "comment", 
      "unitLetter", 
      "vehicleLevel", 
      "teamIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setNationsLimitsS

- Kind: method
- Signature: (self, nations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nations"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setPlayersCountTextS

- Kind: method
- Signature: (self, playersCountText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playersCountText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setStartTimeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setTotalPlayersCountS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setWinnerIfDrawS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.canMoveToAssigned

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.canMoveToUnassigned

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.onCantMoveS

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.requestToAssignMember

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.requestToUnassignMember

- Kind: method
- Signature: (self, accId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.setSelectedFilter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionWindowMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_PrebattleWindow__craftmacineConrtoller", 
    "_PrebattleWindow__handlePrbChannelControllerInited", 
    "_closeSendInvitesWindow", 
    "_dispose", 
    "_doLeave", 
    "_handleCurrentVehicleChanged", 
    "_isInLegacyPreBattle", 
    "_makeAccountsData", 
    "_onRegisterFlashComponent", 
    "_onUserActionReceived", 
    "_populate", 
    "_setRosterList", 
    "bwProto", 
    "canSendInvite", 
    "chat", 
    "getClientID", 
    "isLeaveBtnEnabled", 
    "isPlayerCreator", 
    "isPlayerReady", 
    "isReadyBtnEnabled", 
    "lobbyContext", 
    "onFocusIn", 
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onSourceLoaded", 
    "onWindowClose", 
    "onWindowMinimize", 
    "requestToKickPlayer", 
    "requestToLeave", 
    "requestToReady", 
    "showFAQWindow", 
    "showPrebattleSendInvitesWindow", 
    "startListening", 
    "stopListening", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleWindowMeta.PrebattleWindowMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._PrebattleWindow__handlePrbChannelControllerInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._closeSendInvitesWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._dispose

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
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

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._handleCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._isInLegacyPreBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._makeAccountsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accounts", 
      "playerSortKeyType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._onUserActionReceived

- Kind: method
- Signature: (self, actionIndex, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionIndex", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._populate

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._setRosterList

- Kind: method
- Signature: (self, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.chat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow"
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isLeaveBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isPlayerCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isPlayerReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isReadyBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "actorInfo", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onSourceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.requestToKickPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.requestToLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.requestToReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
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

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.showPrebattleSendInvitesWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.py", 
    "first_line": 145, 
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

- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setClassesLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setCommonLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setFiltersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setNationsLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setPlayersCountTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setStartTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setTotalPlayersCountS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.as_setWinnerIfDrawS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.canMoveToAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.canMoveToUnassigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.onCantMoveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.requestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.requestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta.setSelectedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._PrebattleWindow__handlePrbChannelControllerInited (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._isInLegacyPreBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow._setRosterList (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isLeaveBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isPlayerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.isReadyBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.requestToKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.requestToLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.requestToReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.showPrebattleSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — INHERITS → gui.Scaleform.daapi.view.meta.PrebattleWindowMeta.PrebattleWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.PrebattleWindow — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:47Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 51 relationships.
