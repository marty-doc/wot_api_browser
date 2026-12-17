# gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:34Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseRallyRoomView", 
    "FortClanBattleRoomMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "_BaseRallyRoomView__getRosterSlotCtx", 
    "_BaseRallyRoomView__handleCurrentVehicleChanged", 
    "_BaseRallyRoomView__onVehicleSelectHandler", 
    "_BaseRallyRoomView__setMemberStatus", 
    "_chooseVehicleRequest", 
    "_closeSendInvitesWindow", 
    "_destroyRelatedView", 
    "_dispose", 
    "_getVehicleSelectorDescription", 
    "_getVehicleSelectorVehicles", 
    "_onCacheResync", 
    "_onUserActionReceived", 
    "_onUsersReceived", 
    "_populate", 
    "_selectVehicles", 
    "_setActionButtonState", 
    "_updateMembersData", 
    "_updateRallyData", 
    "_updateVehiclesLabel", 
    "assignSlotRequest", 
    "chooseVehicleRequest", 
    "editDescriptionRequest", 
    "getAvailableSlots", 
    "getCoolDownRequests", 
    "ignoreUserRequest", 
    "initCandidatesDP", 
    "inviteFriendRequest", 
    "isPlayerInSlot", 
    "isPlayerInUnit", 
    "isPlayerReady", 
    "itemsCache", 
    "leaveSlotRequest", 
    "onSlotsHighlihgtingNeed", 
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "rebuildCandidatesDP", 
    "requestToAssign", 
    "requestToChangeComment", 
    "requestToCloseSlot", 
    "requestToKickUser", 
    "requestToLock", 
    "requestToOpen", 
    "requestToUnassign", 
    "requestToUpdateRoster", 
    "sendRequest", 
    "setData", 
    "showFAQWindow", 
    "startListening", 
    "stopListening", 
    "toggleReadyStateRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyRoomViewMeta.BaseRallyRoomViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._chooseVehicleRequest

- Kind: method
- Signature: (self, levelsRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelsRange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._closeSendInvitesWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._destroyRelatedView

- Kind: method
- Signature: (self, container, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "container", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._getVehicleSelectorDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._getVehicleSelectorVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._selectVehicles

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._setActionButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._updateMembersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._updateRallyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._updateVehiclesLabel

- Kind: method
- Signature: (self, minVal, maxVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minVal", 
      "maxVal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.assignSlotRequest

- Kind: method
- Signature: (self, slotIndex, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "playerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.chooseVehicleRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.editDescriptionRequest

- Kind: method
- Signature: (self, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.getAvailableSlots

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.getCoolDownRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.ignoreUserRequest

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.initCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.inviteFriendRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.isPlayerInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.isPlayerInUnit

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.isPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.leaveSlotRequest

- Kind: method
- Signature: (self, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onSlotsHighlihgtingNeed

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.rebuildCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToAssign

- Kind: method
- Signature: (self, pID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToChangeComment

- Kind: method
- Signature: (self, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToCloseSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToKickUser

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToLock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToOpen

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToUnassign

- Kind: method
- Signature: (self, pID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToUpdateRoster

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.toggleReadyStateRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "as_setBattleRoomDataS", 
    "as_setConfigureButtonStateS", 
    "as_setDirectionS", 
    "as_setFiltersDataS", 
    "as_setOpenedS", 
    "as_setReservesDataS", 
    "as_setReservesEnabledS", 
    "as_setTableHeaderS", 
    "as_setTimerDeltaS", 
    "as_updateReadyDirectionsS", 
    "as_updateReadyStatusS", 
    "as_updateTeamHeaderTextS", 
    "onFiltersChange", 
    "onTimerAlert", 
    "onUnfrozenVehicleSlotClick", 
    "openConfigureWindow", 
    "resetFilters", 
    "toggleRoomStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
  ]
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setBattleRoomDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setConfigureButtonStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setDirectionS

- Kind: method
- Signature: (self, value, animationNotAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "animationNotAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setFiltersDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setOpenedS

- Kind: method
- Signature: (self, buttonLabel, statusLabel, tooltipLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "buttonLabel", 
      "statusLabel", 
      "tooltipLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setReservesDataS

- Kind: method
- Signature: (self, reservesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reservesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setReservesEnabledS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setTableHeaderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setTimerDeltaS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_updateReadyDirectionsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_updateReadyStatusS

- Kind: method
- Signature: (self, mineValue, enemyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mineValue", 
      "enemyValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_updateTeamHeaderTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.onFiltersChange

- Kind: method
- Signature: (self, slotIndex, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.onTimerAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.onUnfrozenVehicleSlotClick

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.openConfigureWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.resetFilters

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.toggleRoomStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortClanBattleRoomMeta.py", 
    "first_line": 19, 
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

- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._destroyRelatedView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._getVehicleSelectorDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._getVehicleSelectorVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._onUsersReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._selectVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._setActionButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._updateMembersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._updateRallyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView._updateVehiclesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.assignSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.editDescriptionRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.getAvailableSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.ignoreUserRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.initCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.isPlayerInSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.isPlayerInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.leaveSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onSlotsHighlihgtingNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.rebuildCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToAssign (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToChangeComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToCloseSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToKickUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToUnassign (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.requestToUpdateRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView.toggleReadyStateRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.BaseRallyRoomView — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyRoomViewMeta.BaseRallyRoomViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setBattleRoomDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setConfigureButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setDirectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setFiltersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setReservesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setReservesEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setTableHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_setTimerDeltaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_updateReadyDirectionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_updateReadyStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.as_updateTeamHeaderTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.onTimerAlert (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.onUnfrozenVehicleSlotClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.openConfigureWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta.toggleRoomStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:34Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 79 relationships.
