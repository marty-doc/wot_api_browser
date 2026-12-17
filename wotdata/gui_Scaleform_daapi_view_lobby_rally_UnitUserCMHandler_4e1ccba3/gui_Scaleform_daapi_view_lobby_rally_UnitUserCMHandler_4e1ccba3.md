# gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:24Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ARTILLERY_COMMANDER", 
    "BOOST_TYPE", 
    "BaseUserCMHandler", 
    "GIVE_ARTILLERY_EQUIPMENT_COMMANDER", 
    "GIVE_INSPIRE_EQUIPMENT_COMMANDER", 
    "GIVE_LEADERSHIP", 
    "GiveEquipmentCommanderCtx", 
    "GiveLeadershipUnitCtx", 
    "IGlobalListener", 
    "INSPIRE_COMMANDER", 
    "KICK_FROM_UNIT", 
    "KickPlayerUnitCtx", 
    "MENU", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "SUPPORT_TYPE", 
    "TAKE_ARTILLERY_EQUIPMENT_COMMANDER", 
    "TAKE_INSPIRE_EQUIPMENT_COMMANDER", 
    "TAKE_LEADERSHIP", 
    "USER", 
    "UnitUserCMHandler", 
    "absolute_import", 
    "adisp_process", 
    "getAccountDatabaseID", 
    "giveArtilleryEquipmentCommander", 
    "giveInspireEquipmentCommander", 
    "giveLeadership", 
    "kickPlayerFromUnit", 
    "proto_getter", 
    "registerLobbyContexMenuHandler", 
    "takeArtilleryEquipmentCommander", 
    "takeInspireEquipmentCommander", 
    "takeLeadership"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.ARTILLERY_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BOOST_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler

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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addAppealInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addChannelInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addClanProfileInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addContactsNoteInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addIgnoreInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addInviteClanInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addMutedInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addPrebattleInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addRejectFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addRemoveFriendInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addRemoveFromGroupInfo

- Kind: method
- Signature: (self, options, isIgnored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addSquadInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addVehicleInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._getContexMenuHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._getUseCmInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._makeAIBotOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.canInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.createSquad

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.doSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.getOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.isSquadAlreadyCreated

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GIVE_ARTILLERY_EQUIPMENT_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GIVE_INSPIRE_EQUIPMENT_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GIVE_LEADERSHIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GiveEquipmentCommanderCtx__databaseID", 
    "_GiveEquipmentCommanderCtx__role", 
    "getPlayerID", 
    "getRequestType", 
    "getRole"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_GiveLeadershipUnitCtx__databaseID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.INSPIRE_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KICK_FROM_UNIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx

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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU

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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.SUPPORT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.TAKE_ARTILLERY_EQUIPMENT_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.TAKE_INSPIRE_EQUIPMENT_COMMANDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.TAKE_LEADERSHIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.USER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_addMutedInfo", 
    "_addPrebattleInfo", 
    "_addSquadInfo", 
    "_addStrongholdsInfo", 
    "_canGiveEquipmentCommander", 
    "_canGiveLeadership", 
    "_canKick", 
    "_canTakeEquipmentCommander", 
    "_canTakeLeadership", 
    "bwProto", 
    "fini", 
    "giveEquipmentCommander", 
    "giveLeadership", 
    "isSquadCreator", 
    "kickPlayerFromUnit", 
    "onCommanderIsReady", 
    "onUnitMembersListChanged", 
    "onUnitPlayerRemoved", 
    "takeLeadership"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addMutedInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addPrebattleInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addSquadInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addStrongholdsInfo

- Kind: method
- Signature: (self, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canGiveEquipmentCommander

- Kind: method
- Signature: (self, equipmentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canGiveLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canTakeEquipmentCommander

- Kind: method
- Signature: (self, equipmentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canTakeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.giveEquipmentCommander

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.giveLeadership

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.kickPlayerFromUnit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.onCommanderIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.takeLeadership

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler", 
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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.adisp_process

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

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.giveArtilleryEquipmentCommander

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.giveInspireEquipmentCommander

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.giveLeadership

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.kickPlayerFromUnit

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.registerLobbyContexMenuHandler

- Kind: function
- Signature: (optionID, commandHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "optionID", 
      "commandHandler"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.takeArtilleryEquipmentCommander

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.takeInspireEquipmentCommander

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.takeLeadership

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/UnitUserCMHandler.py", 
    "first_line": 33, 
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

- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addAppealInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addChannelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addClanProfileInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addContactsNoteInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addFriendshipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addIgnoreInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addInviteClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addMutedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addRejectFriendshipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addRemoveFriendInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addRemoveFromGroupInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addSquadInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._getContexMenuHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._getUseCmInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler._makeAIBotOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.canInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.createSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.isSquadAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.isSquadCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.BaseUserCMHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx.getRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveEquipmentCommanderCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.GiveLeadershipUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.KickPlayerUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.USER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addMutedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addSquadInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._addStrongholdsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canGiveEquipmentCommander (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canGiveLeadership (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canTakeEquipmentCommander (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler._canTakeLeadership (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.giveEquipmentCommander (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.giveLeadership (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.isSquadCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.kickPlayerFromUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.onCommanderIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler.takeLeadership (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.UnitUserCMHandler — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.proto_getter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.UnitUserCMHandler.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:24Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 109 relationships.
