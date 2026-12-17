# messenger.gui.Scaleform.data.contacts_cm_handlers runtime API

- Module: messenger.gui.Scaleform.data.contacts_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:37Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.contacts_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AbstractContextMenuCollectEventsHandler", 
    "BaseUserCMHandler", 
    "CONTACTS_ACTION_ID", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "MENU", 
    "MESSENGER", 
    "PlayerContactsCMHandler", 
    "SimpleContactsCMHandler", 
    "USER_TAG", 
    "absolute_import", 
    "collectLobbyContexMenuHandler", 
    "createContactNote", 
    "editContactNote", 
    "editGroup", 
    "events", 
    "normalizeGroupId", 
    "registerLobbyContexMenuHandler", 
    "rejectFriendship", 
    "removeContactNote", 
    "removeFromGroup", 
    "removeGroup"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContexMenuHandler", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler._getContexMenuHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler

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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addAppealInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addChannelInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addClanProfileInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addContactsNoteInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addIgnoreInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addInviteClanInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addMutedInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addPrebattleInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addRejectFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addRemoveFriendInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addRemoveFromGroupInfo

- Kind: method
- Signature: (self, options, isIgnored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addSquadInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addVehicleInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._getContexMenuHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._getUseCmInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._makeAIBotOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.canInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.createSquad

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.doSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.getOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.isSquadAlreadyCreated

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler"
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler"
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.CONTACTS_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CREATE_CONTACT_NOTE", 
    "EDIT_CONTACT_NOTE", 
    "EDIT_GROUP", 
    "REJECT_FRIENDSHIP", 
    "REMOVE_CONTACT_NOTE", 
    "REMOVE_FROM_GROUP", 
    "REMOVE_GROUP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU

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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MENU", 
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

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1324, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
  

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "operationName", 
      "currencyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_addContactsNoteInfo", 
    "_addRejectFriendshipInfo", 
    "_addRemoveFromGroupInfo", 
    "_clearFlashValues", 
    "_initFlashValues"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._addContactsNoteInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._addRejectFriendshipInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "userCMInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._addRemoveFromGroupInfo

- Kind: method
- Signature: (self, options, isIgnored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "options", 
      "isIgnored"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_clearFlashValues", 
    "_generateOptions", 
    "_getContexMenuHandler", 
    "_initFlashValues"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._getContexMenuHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.collectLobbyContexMenuHandler

- Kind: function
- Signature: (optionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.createContactNote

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.editContactNote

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.editGroup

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.normalizeGroupId

- Kind: function
- Signature: (itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.registerLobbyContexMenuHandler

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

### messenger.gui.Scaleform.data.contacts_cm_handlers.rejectFriendship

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.removeContactNote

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.removeFromGroup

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_cm_handlers.removeGroup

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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_cm_handlers.py", 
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

- messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler._getContexMenuHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler.onOptionSelect (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.AbstractContextMenuCollectEventsHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addAppealInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addChannelInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addClanProfileInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addContactsNoteInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addFriendshipInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addIgnoreInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addInviteClanInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addMutedInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addRejectFriendshipInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addRemoveFriendInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addRemoveFromGroupInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addSquadInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._addVehicleInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._clearFlashValues (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._generateOptions (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._getContexMenuHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._getUseCmInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._initFlashValues (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler._makeAIBotOptions (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.canInvite (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.createSquad (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.doSelect (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.getOptions (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.isSquadAlreadyCreated (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.isSquadCreator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.prbDispatcher (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler.prbEntity (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.BaseUserCMHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.CONTACTS_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.addListener (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.addRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.fireEvent (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.removeListener (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity.removeRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.classesShort (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.denunciation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.header_level (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.levels (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.nations (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.tank_params (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MENU.tankmen (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._addContactsNoteInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._addRejectFriendshipInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._addRemoveFromGroupInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._clearFlashValues (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler._initFlashValues (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.PlayerContactsCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._clearFlashValues (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._generateOptions (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._getContexMenuHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler._initFlashValues (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.SimpleContactsCMHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_cm_handlers.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_cm_handlers — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:37Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 108 relationships.
