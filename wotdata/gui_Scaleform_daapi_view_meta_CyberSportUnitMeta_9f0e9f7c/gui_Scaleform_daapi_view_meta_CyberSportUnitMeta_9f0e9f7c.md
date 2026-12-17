# gui.Scaleform.daapi.view.meta.CyberSportUnitMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.CyberSportUnitMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:20Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseRallyRoomView", 
    "CyberSportUnitMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView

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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._chooseVehicleRequest

- Kind: method
- Signature: (self, levelsRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._closeSendInvitesWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._destroyRelatedView

- Kind: method
- Signature: (self, container, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._getVehicleSelectorDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._getVehicleSelectorVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._selectVehicles

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._setActionButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._updateMembersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._updateRallyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._updateVehiclesLabel

- Kind: method
- Signature: (self, minVal, maxVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.assignSlotRequest

- Kind: method
- Signature: (self, slotIndex, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.chooseVehicleRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.editDescriptionRequest

- Kind: method
- Signature: (self, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.getAvailableSlots

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.getCoolDownRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.ignoreUserRequest

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.initCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.inviteFriendRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.isPlayerInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.isPlayerInUnit

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.isPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.leaveSlotRequest

- Kind: method
- Signature: (self, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onSlotsHighlihgtingNeed

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.rebuildCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToAssign

- Kind: method
- Signature: (self, pID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToChangeComment

- Kind: method
- Signature: (self, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToCloseSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToKickUser

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToLock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToOpen

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToUnassign

- Kind: method
- Signature: (self, pID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToUpdateRoster

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.toggleReadyStateRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_closeSlotS", 
    "as_lockUnitS", 
    "as_openSlotS", 
    "as_setOpenedS", 
    "as_setPlayerCountLblS", 
    "as_setTotalLabelS", 
    "as_updateSlotSettingsS", 
    "cancelRosterSlotsSettings", 
    "lockSlotRequest", 
    "resultRosterSlotsSettings", 
    "showSettingsRoster", 
    "toggleFreezeRequest", 
    "toggleStatusRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
  ]
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_closeSlotS

- Kind: method
- Signature: (self, slotIdx, cost, slotsLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "cost", 
      "slotsLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_lockUnitS

- Kind: method
- Signature: (self, isLocked, slotsLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLocked", 
      "slotsLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_openSlotS

- Kind: method
- Signature: (self, slotIdx, canBeTaken, slotsLabel, compatibleVehiclesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "canBeTaken", 
      "slotsLabel", 
      "compatibleVehiclesCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_setOpenedS

- Kind: method
- Signature: (self, isOpened, statusLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isOpened", 
      "statusLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_setPlayerCountLblS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_setTotalLabelS

- Kind: method
- Signature: (self, hasTotalLevelError, totalLevelLabel, totalLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hasTotalLevelError", 
      "totalLevelLabel", 
      "totalLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_updateSlotSettingsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.cancelRosterSlotsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.lockSlotRequest

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.resultRosterSlotsSettings

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.showSettingsRoster

- Kind: method
- Signature: (self, vaue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vaue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.toggleFreezeRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.toggleStatusRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CyberSportUnitMeta.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._destroyRelatedView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._getVehicleSelectorDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._getVehicleSelectorVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._onUsersReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._selectVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._setActionButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._updateMembersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._updateRallyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView._updateVehiclesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.assignSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.editDescriptionRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.getAvailableSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.ignoreUserRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.initCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.isPlayerInSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.isPlayerInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.leaveSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onSlotsHighlihgtingNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.rebuildCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToAssign (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToChangeComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToCloseSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToKickUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToUnassign (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.requestToUpdateRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView.toggleReadyStateRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.BaseRallyRoomView — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyRoomViewMeta.BaseRallyRoomViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_closeSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_lockUnitS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_openSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_setOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_setPlayerCountLblS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_setTotalLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.as_updateSlotSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.cancelRosterSlotsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.lockSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.resultRosterSlotsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.showSettingsRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.toggleFreezeRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta.toggleStatusRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportUnitMeta.CyberSportUnitMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:20Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 74 relationships.
