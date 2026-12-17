# comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:10Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseUserCMHandler", 
    "Comp7LeaderboardCMHandler", 
    "IComp7Controller", 
    "MENU", 
    "PREBATTLE_ACTION_NAME", 
    "PrimeTimeStatus", 
    "USER", 
    "UserVehicleCMHandler", 
    "absolute_import", 
    "addComp7SquadInfo", 
    "createComp7Squad", 
    "dependency", 
    "findFirst"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_BaseUserCMHandler__battleRoyale", 
    "_BaseUserCMHandler__epicCtrl", 
    "_BaseUserCMHandler__eventBattlesCtrl", 
    "_BaseUserCMHandler__mapboxCtrl", 
    "_BaseUserCMHandler__winbackController", 
    "_addAppealInfo", 
    "_addChannelInfo", 
    "_addClanProfileInfo", 
    "_addContactsNoteInfo", 
    "_addFriendshipInfo", 
    "_addIgnoreInfo", 
    "_addInviteClanInfo", 
    "_addMutedInfo", 
    "_addPrebattleInfo", 
    "_addRejectFriendshipInfo", 
    "_addRemoveFriendInfo", 
    "_addRemoveFromGroupInfo", 
    "_addSquadInfo", 
    "_addVehicleInfo", 
    "_clearFlashValues", 
    "_generateOptions", 
    "_getContexMenuHandler", 
    "_getUseCmInfo", 
    "_initFlashValues", 
    "_makeAIBotOptions", 
    "canInvite", 
    "clanCtrl", 
    "createSquad", 
    "doSelect", 
    "eventsCache", 
    "getOptions", 
    "isSquadAlreadyCreated", 
    "isSquadCreator", 
    "itemsCache", 
    "lobbyContext", 
    "platoonCtrl", 
    "prbDispatcher", 
    "prbEntity", 
    "proto", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addAppealInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addChannelInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addClanProfileInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addContactsNoteInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addIgnoreInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addInviteClanInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addMutedInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addPrebattleInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRejectFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFriendInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFromGroupInfo

- Kind: method
- Signature: (self, options, isIgnored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "isIgnored"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addSquadInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addVehicleInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getContexMenuHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getUseCmInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._makeAIBotOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.canInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.createSquad

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbActionName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "squad"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.doSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prebattleActionName", 
      "accountsToInvite", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.getOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadAlreadyCreated

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.Comp7LeaderboardCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_generateOptions"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.Comp7LeaderboardCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.Comp7LeaderboardCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "COMP7_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CREATE_COMP7_SQUAD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.lobby_constants.USER"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_generateOptions", 
    "_manageVehCompareOptions", 
    "comparisonBasket", 
    "fini", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._manageVehCompareOptions

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.addComp7SquadInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.createComp7Squad

- Kind: function
- Signature: (cm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/user_cm_handlers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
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

- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addAppealInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addChannelInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addClanProfileInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addContactsNoteInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addFriendshipInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addIgnoreInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addInviteClanInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addMutedInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRejectFriendshipInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFriendInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFromGroupInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addSquadInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addVehicleInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._clearFlashValues (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._generateOptions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getContexMenuHandler (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getUseCmInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._initFlashValues (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._makeAIBotOptions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.canInvite (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.createSquad (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.doSelect (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.getOptions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadAlreadyCreated (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadCreator (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbDispatcher (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbEntity (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.Comp7LeaderboardCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.Comp7LeaderboardCMHandler._generateOptions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.Comp7LeaderboardCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.classesShort (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.denunciation (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_level (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.nations (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tank_params (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankmen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER — INHERITS → gui.Scaleform.daapi.view.lobby.lobby_constants.USER (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._generateOptions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._manageVehCompareOptions (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.fini (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.onOptionSelect (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.user_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:10Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 139 relationships.
