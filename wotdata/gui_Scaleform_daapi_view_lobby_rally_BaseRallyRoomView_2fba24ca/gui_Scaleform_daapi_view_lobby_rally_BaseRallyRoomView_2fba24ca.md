# gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:20Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AssignUnitCtx", 
    "BaseRallyRoomView", 
    "BaseRallyRoomViewMeta", 
    "CACHE_SYNC_REASON", 
    "CTRL_ENTITY_TYPE", 
    "CYBERSPORT", 
    "CYBER_SPORT_ALIASES", 
    "ChangeCommentUnitCtx", 
    "ChangeOpenedUnitCtx", 
    "CloseSlotUnitCtx", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "KickPlayerUnitCtx", 
    "LOG_DEBUG", 
    "LockUnitCtx", 
    "MESSENGER_VIEW_ALIAS", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "REQUEST_TYPE", 
    "REQ_CRITERIA", 
    "RosterSlotCtx", 
    "SFViewLoadParams", 
    "SetRostersSlotsUnitCtx", 
    "SetVehicleUnitCtx", 
    "UNIT_SLOT", 
    "WindowLayer", 
    "absolute_import", 
    "account_helpers", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "g_messengerEvents", 
    "i18n", 
    "iterVehTypeCDsInNationGroup", 
    "text_styles", 
    "vo_converters"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AssignUnitCtx__pID", 
    "_AssignUnitCtx__slotIdx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx", 
    "isRemove"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.isRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView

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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._chooseVehicleRequest

- Kind: method
- Signature: (self, levelsRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._closeSendInvitesWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._destroyRelatedView

- Kind: method
- Signature: (self, container, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._selectVehicles

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._setActionButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateMembersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateRallyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateVehiclesLabel

- Kind: method
- Signature: (self, minVal, maxVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.assignSlotRequest

- Kind: method
- Signature: (self, slotIndex, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.chooseVehicleRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.editDescriptionRequest

- Kind: method
- Signature: (self, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getAvailableSlots

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getCoolDownRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.ignoreUserRequest

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.initCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.inviteFriendRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInUnit

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.leaveSlotRequest

- Kind: method
- Signature: (self, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onSlotsHighlihgtingNeed

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.rebuildCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToAssign

- Kind: method
- Signature: (self, pID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToChangeComment

- Kind: method
- Signature: (self, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToCloseSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToKickUser

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToLock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToOpen

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUnassign

- Kind: method
- Signature: (self, pID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUpdateRoster

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.toggleReadyStateRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView", 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "as_getCandidatesDPS", 
    "as_highlightSlotsS", 
    "as_setActionButtonStateS", 
    "as_setCommentS", 
    "as_setMemberOfflineS", 
    "as_setMemberStatusS", 
    "as_setMemberVehicleS", 
    "as_setMembersS", 
    "as_setVehiclesTitleS", 
    "as_updateRallyS", 
    "assignSlotRequest", 
    "chooseVehicleRequest", 
    "editDescriptionRequest", 
    "ignoreUserRequest", 
    "inviteFriendRequest", 
    "leaveSlotRequest", 
    "onSlotsHighlihgtingNeed", 
    "showFAQWindow", 
    "toggleReadyStateRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_getCandidatesDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_highlightSlotsS

- Kind: method
- Signature: (self, slotsIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setActionButtonStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setCommentS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberOfflineS

- Kind: method
- Signature: (self, slotIndex, isOffline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "isOffline"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberStatusS

- Kind: method
- Signature: (self, slotIndex, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberVehicleS

- Kind: method
- Signature: (self, slotIdx, slotCost, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "slotCost", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMembersS

- Kind: method
- Signature: (self, hasRestrictions, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hasRestrictions", 
      "slots"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setVehiclesTitleS

- Kind: method
- Signature: (self, value, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "tooltip"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_updateRallyS

- Kind: method
- Signature: (self, rally)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rally"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.assignSlotRequest

- Kind: method
- Signature: (self, slotIndex, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "playerId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.chooseVehicleRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.editDescriptionRequest

- Kind: method
- Signature: (self, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "description"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.ignoreUserRequest

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.inviteFriendRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.leaveSlotRequest

- Kind: method
- Signature: (self, playerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.onSlotsHighlihgtingNeed

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.toggleReadyStateRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyRoomViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 231, 
  "attribute_names": [
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTSELECTED", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTVALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_VALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_TITLE", 
    "BUTTON_CHOOSEVEHICLES_SELECTED", 
    "BUTTON_MEDALLION_ADDSLOTSETTINGS", 
    "BUTTON_MEDALLION_AVAILABLEQUANTITY", 
    "BUTTON_MEDALLION_CHOOSEVEHICLE", 
    "CSANIMATION_APPLYBTN_LABEL", 
    "CSANIMATION_DESCRIPTION", 
    "CSANIMATION_HEADER", 
    "INTROVIEW_LEFTBLOCK_BTNLABEL", 
    "INTROVIEW_LEFTBLOCK_DESCR", 
    "INTROVIEW_LEFTBLOCK_HEADER", 
    "INTROVIEW_RIGHTBLOCK_BTNLABEL", 
    "INTROVIEW_RIGHTBLOCK_DESCR", 
    "INTROVIEW_RIGHTBLOCK_HEADER", 
    "INVITESANDREQUESTSWINDOW_ACCEPTED", 
    "INVITESANDREQUESTSWINDOW_CANCELLED", 
    "INVITESANDREQUESTSWINDOW_OFFICERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_ONLYINVITESCHECKBOX", 
    "INVITESANDREQUESTSWINDOW_OWNERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_PLAYERNAME", 
    "INVITESANDREQUESTSWINDOW_REJECTED", 
    "INVITESANDREQUESTSWINDOW_STATUS", 
    "INVITESANDREQUESTSWINDOW_TITLE", 
    "INVITESANDREQUESTSWINDOW_WINDOWTITLE", 
    "RALLYINFO_PROFILEBTN_LABEL", 
    "RESPAWN_CHATHEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_HEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_NOTREADY", 
    "RESPAWN_ENEMYTEAMSTATUS_READY", 
    "RESPAWN_FIGHT_LABEL", 
    "RESPAWN_FIGHT_STATUS_COMMANDER", 
    "RESPAWN_FIGHT_STATUS_PRIVATE", 
    "RESPAWN_STATUS_INFO", 
    "RESPAWN_STATUS_READY", 
    "RESPAWN_STATUS_WARNING", 
    "RESPAWN_TEAM_POINTS", 
    "RESPAWN_TEAM_TEAMMEMBERS", 
    "RESPAWN_TEAM_TEAMVEHICLESSTUB", 
    "SELECTEDFORMATION_JOINUNITSECTION_HEADER", 
    "SQUADWINDOW_WAITINGFORBATTLE", 
    "STATICFORMATIONSTATSVIEW_SEASONFILTER", 
    "TEXTLOADING_LOADING", 
    "UNITVIEW_HEADER", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CANCELLBL", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXSECONDS", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_MAINTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CANCELLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_MAINTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CANCELLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CXTDNMMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMYRESPAWN_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMY_MAINTEXT", 
    "WINDOW_AUTOSEARCH_WAITINGPLAYERS_MAINTEXT", 
    "WINDOW_BACKBTNLBL", 
    "WINDOW_INTRO_AUTO_BTN", 
    "WINDOW_INTRO_AUTO_BTNLBL", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_DISABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_ENABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_TITLE", 
    "WINDOW_INTRO_AUTO_DESCRIPTION", 
    "WINDOW_INTRO_AUTO_TITLE", 
    "WINDOW_INTRO_AUTO_VEHICLELBL", 
    "WINDOW_INTRO_CREATE_BTN_ADDPLAYERS", 
    "WINDOW_INTRO_CREATE_BTN_ASSEMBLETEAM", 
    "WINDOW_INTRO_CREATE_BTN_JOINTEAM", 
    "WINDOW_INTRO_CREATE_BTN_LOOK", 
    "WINDOW_INTRO_CREATE_BTN_PRIVATE_SEESTAFF", 
    "WINDOW_INTRO_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_BTN", 
    "WINDOW_INTRO_SEARCH_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_TITLE", 
    "WINDOW_INTRO_TEAM_DESCRIPTION_CREATEBATTLEROOM", 
    "WINDOW_INTRO_TITLE", 
    "WINDOW_INTRO_UNAVAILABLEWAITING", 
    "WINDOW_ROSTERSLOTSETTINGS_BOTTOMRESULT", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_RANGE", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_VEHICLE", 
    "WINDOW_ROSTERSLOTSETTINGS_TITLE", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_CANCELBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_HEADERTEXT", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_NATIONFIELDSET", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_SUBMITBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLELEVEL", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLETYPE", 
    "WINDOW_STATICRALLYINFO_CANCELBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOINBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOININFO_ALREADYJOINED", 
    "WINDOW_STATICRALLYINFO_JOININFO_APPLICATIONCOOLDOWN", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESS", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESSOTHER", 
    "WINDOW_STATICRALLYINFO_JOININFO_JOIN", 
    "WINDOW_STATICRALLYINFO_LADDERINFO", 
    "WINDOW_STATICRALLYINFO_NOAWARDS", 
    "WINDOW_STATICRALLYINFO_NORALLYSELECTED", 
    "WINDOW_STATICRALLYINFO_STATICRALLY_STATSWINSPERCENT", 
    "WINDOW_STATICRALLYINFO_STATSBATTLESCOUNT", 
    "WINDOW_TITLE", 
    "WINDOW_UNITLISTVIEW_CREATE_BTN", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_COMMON", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_MEMBER", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_MEMBER", 
    "WINDOW_UNITLISTVIEW_FOUNDTEAMSDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOITEMS", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_BTN", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOUNITSELECTED", 
    "WINDOW_UNITLISTVIEW_REFRESHLIST", 
    "WINDOW_UNITLISTVIEW_RENDERER_NEXT", 
    "WINDOW_UNITLISTVIEW_RENDERER_PREVIOUS", 
    "WINDOW_UNITLISTVIEW_RENDERER_REQUIREDVEHICLES", 
    "WINDOW_UNITLISTVIEW_RENDERER_SHOWMORE", 
    "WINDOW_UNITLISTVIEW_SELECTEDTEAM", 
    "WINDOW_UNITLISTVIEW_SORT_LABEL", 
    "WINDOW_UNITLISTVIEW_TEAM", 
    "WINDOW_UNITLISTVIEW_TEAMDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_TITLE", 
    "WINDOW_UNITLISTVIEW_VEHICLES", 
    "WINDOW_UNIT_APPLYSLOTSSETTINGS", 
    "WINDOW_UNIT_AUTORECRUIT", 
    "WINDOW_UNIT_CANCELSLOTSETTINGS", 
    "WINDOW_UNIT_CANDIDATES", 
    "WINDOW_UNIT_CANDIDATES_LEGIONARIES", 
    "WINDOW_UNIT_CANDIDATES_TEAM", 
    "WINDOW_UNIT_CHAT", 
    "WINDOW_UNIT_CLOSEROOM", 
    "WINDOW_UNIT_DESCRIPTION", 
    "WINDOW_UNIT_DESCRIPTIONDEFAULT", 
    "WINDOW_UNIT_FIGHT", 
    "WINDOW_UNIT_INVITEFRIEND", 
    "WINDOW_UNIT_LEAVE", 
    "WINDOW_UNIT_LOCKSLOT", 
    "WINDOW_UNIT_MESSAGE_CANDIDATE", 
    "WINDOW_UNIT_MESSAGE_CURFEW", 
    "WINDOW_UNIT_MESSAGE_FALLOUTGROUPNOTREADY", 
    "WINDOW_UNIT_MESSAGE_FALLOUTLEVEL", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_LEVELRANGE", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_REQUIREDLEVEL", 
    "WINDOW_UNIT_MESSAGE_FORTIFICATIONNOTAVAILABLE", 
    "WINDOW_UNIT_MESSAGE_GETNOTREADY", 
    "WINDOW_UNIT_MESSAGE_GETREADY", 
    "WINDOW_UNIT_MESSAGE_HAS_FROZEN_VEHICLES", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERY", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYBATTLE", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYSORTIE", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_ENUM", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_UNRESOLVED", 
    "WINDOW_UNIT_MESSAGE_IN_PLAYERS_MATCHING", 
    "WINDOW_UNIT_MESSAGE_LEVEL", 
    "WINDOW_UNIT_MESSAGE_MAINTENANCE", 
    "WINDOW_UNIT_MESSAGE_MINSLOTS", 
    "WINDOW_UNIT_MESSAGE_PLAY_LIMITS_IS_ACTIVE", 
    "WINDOW_UNIT_MESSAGE_PREVIEWVEHICLEISPRESENT", 
    "WINDOW_UNIT_MESSAGE_READY", 
    "WINDOW_UNIT_MESSAGE_SQUADINBATTLE", 
    "WINDOW_UNIT_MESSAGE_TAKESLOTINROSTER", 
    "WINDOW_UNIT_MESSAGE_UNITISFULL", 
    "WINDOW_UNIT_MESSAGE_UNITISLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_BROKEN", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_CREWNOTFULL", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ISINBATTLE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_NOTENOUGHVEHICLES", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_RENTISOVER", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ROTATIONGROUPLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT.window_unit_message_invalidlevelerror

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CYBERSPORT.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBER_SPORT_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ChangeCommentUnitCtx__comment", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.isCommentChanged

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ChangeOpenedUnitCtx__isOpened", 
    "getRequestType", 
    "isOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CloseSlotUnitCtx__isClosed", 
    "_CloseSlotUnitCtx__slotIdx", 
    "getRequestType", 
    "getSlotIdx", 
    "isClosed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.isClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_KickPlayerUnitCtx__databaseID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LockUnitCtx__isLocked", 
    "getRequestType", 
    "isLocked"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.MESSENGER_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCriteria"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx.getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SetRostersSlotsUnitCtx__items", 
    "addRosterSlot", 
    "getRequestType", 
    "getRosterSlots"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.addRosterSlot

- Kind: method
- Signature: (self, rosterSlotIdx, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rosterSlotIdx", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRosterSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehTypeCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.UNIT_SLOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestVehTypeCD"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 162, 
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

- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.isRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_getCandidatesDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_highlightSlotsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setActionButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setCommentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberOfflineS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMembersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setVehiclesTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_updateRallyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.assignSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.editDescriptionRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.ignoreUserRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.leaveSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.onSlotsHighlihgtingNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.toggleReadyStateRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._destroyRelatedView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUsersReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._selectVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._setActionButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateMembersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateRallyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateVehiclesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.assignSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.editDescriptionRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getAvailableSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.ignoreUserRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.initCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.leaveSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onSlotsHighlihgtingNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.rebuildCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToAssign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToChangeComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToCloseSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToKickUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUnassign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUpdateRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.toggleReadyStateRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyRoomViewMeta.BaseRallyRoomViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBER_SPORT_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.isCommentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.isClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.isLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.MESSENGER_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx.getCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.addRosterSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRosterSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — IMPORTS → gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:20Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 149 relationships.
