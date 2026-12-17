# gui.prb_control.formatters.invites runtime API

- Module: gui.prb_control.formatters.invites
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:58Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### gui.prb_control.formatters.invites

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AutoInviteTextFormatter", 
    "CONST_CONTAINER", 
    "ILobbyContext", 
    "IWinbackController", 
    "InviteFormatter", 
    "PRB_INVITE_STATE", 
    "PREBATTLE_LEAVE_PREFIX", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_NAMES", 
    "PrbAutoInviteInfo", 
    "PrbExternalBattleInviteHtmlTextFormatter", 
    "PrbInviteHtmlTextFormatter", 
    "PrbInviteTitleFormatter", 
    "QUEUE_LEAVE_PREFIX", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_NAMES", 
    "R", 
    "_PRB_INVITE_PART_KEYS", 
    "_PrbInviteInfo", 
    "_PrbInvitePart", 
    "_R_INVITES", 
    "_formatInvite", 
    "_logger", 
    "backport", 
    "collectPrbInviteHtmlFormatter", 
    "dependency", 
    "getAcceptNotAllowedText", 
    "getLeaveOrChangeText", 
    "getModeNameKwargs", 
    "getPrbInviteHtmlFormatter", 
    "getPrbInviteStateName", 
    "getPrbName", 
    "getPreQueueName", 
    "getPrebattleFullDescription", 
    "getPrebattleStartTimeString", 
    "htmlEscape", 
    "logging", 
    "makeHtmlString", 
    "passCensor", 
    "prbAutoInvitesProperty", 
    "prbDispatcherProperty", 
    "prbInvitesProperty", 
    "registerPrbInvitesHtmlFormatter"
  ]
}

### gui.prb_control.formatters.invites.AutoInviteTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getNote", 
    "getText", 
    "prbAutoInvites", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.getNote

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.getText

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbAutoInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter"
}

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter"
}

### gui.prb_control.formatters.invites.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.formatters.invites.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.formatters.invites.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

### gui.prb_control.formatters.invites.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

### gui.prb_control.formatters.invites.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.formatters.invites.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

### gui.prb_control.formatters.invites.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

### gui.prb_control.formatters.invites.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

### gui.prb_control.formatters.invites.InviteFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCtx", 
    "getNote", 
    "getText"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.formatters.invites.InviteFormatter.getCtx

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.InviteFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.InviteFormatter.getNote

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.InviteFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.InviteFormatter.getText

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.InviteFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PRB_INVITE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCEPTED", 
    "DECLINED", 
    "ERROR", 
    "EXPIRED", 
    "OLD_MAPPING", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED", 
    "getFromNewState", 
    "getFromOldState"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromNewState

- Kind: method
- Signature: (cls, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PRB_INVITE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromOldState

- Kind: method
- Signature: (cls, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PRB_INVITE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PREBATTLE_LEAVE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.formatters.invites.PREBATTLE_TYPE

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

### gui.prb_control.formatters.invites.PrbAutoInviteInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_dict", 
    "getID", 
    "getTitle", 
    "prbAutoInvites"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites._PrbInviteInfo"
  ]
}

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.as_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.prbAutoInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo"
}

### gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getComment"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
  ]
}

### gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter.getComment

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getTitle", 
    "canAcceptInvite", 
    "getComment", 
    "getIconName", 
    "getIconPath", 
    "getNote", 
    "getState", 
    "getText", 
    "getTitle", 
    "getWarning", 
    "prbDispatcher", 
    "prbInvites", 
    "updateTooltips"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter._getTitle

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.canAcceptInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getComment

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconName

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invite", 
      "pathMaker"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getNote

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getState

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getText

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getTitle

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getWarning

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.updateTooltips

- Kind: method
- Signature: (self, invite, canAccept, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invite", 
      "canAccept", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.PrbInviteTitleFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

### gui.prb_control.formatters.invites.PrbInviteTitleFormatter.getText

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteTitleFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.QUEUE_LEAVE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.formatters.invites.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.formatters.invites._PrbInviteInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_dict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.formatters.invites._PrbInviteInfo.as_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.formatters.invites._PrbInviteInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites._PrbInvitePart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENT", 
    "NOTE", 
    "STATE", 
    "TITLE", 
    "TITLE_CREATOR_NAME", 
    "WARNING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.prb_control.formatters.invites._formatInvite

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "inviteType", 
      "values", 
      "maySkipValue"
    ], 
    "code_flags": 75, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.formatters.invites._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.formatters.invites.collectPrbInviteHtmlFormatter

- Kind: function
- Signature: (prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getAcceptNotAllowedText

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

### gui.prb_control.formatters.invites.getLeaveOrChangeText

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

### gui.prb_control.formatters.invites.getModeNameKwargs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "entityType", 
      "isQueue"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/prb_helpers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getPrbInviteHtmlFormatter

- Kind: function
- Signature: (invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getPrbInviteStateName

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getPrbName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prbType", 
      "lowercase"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getPreQueueName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "lowercase"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getPrebattleFullDescription

- Kind: function
- Signature: (extraData=, escapeHtml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.getPrebattleStartTimeString

- Kind: function
- Signature: (startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "startTime"
    ], 
    "code_flags": 131139, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.htmlEscape

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/html/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.formatters.invites.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.invites.prbAutoInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.formatters.invites.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.formatters.invites.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.formatters.invites.registerPrbInvitesHtmlFormatter

- Kind: function
- Signature: (prbTypes, formatterCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prbTypes", 
      "formatterCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 510, 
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

- gui.prb_control.formatters.invites.AutoInviteTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.AutoInviteTextFormatter.getNote (Runtime class dictionary)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.AutoInviteTextFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter — DECLARES_PROPERTY → gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbAutoInvites (Runtime property descriptor)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter — DECLARES_PROPERTY → gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbDispatcher (Runtime property descriptor)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter — INHERITS → gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.CONST_CONTAINER — DECLARES_METHOD → gui.prb_control.formatters.invites.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER — DECLARES_METHOD → gui.prb_control.formatters.invites.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER — DECLARES_METHOD → gui.prb_control.formatters.invites.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER — DECLARES_METHOD → gui.prb_control.formatters.invites.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER — DECLARES_METHOD → gui.prb_control.formatters.invites.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER — DECLARES_METHOD → gui.prb_control.formatters.invites.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_METHOD → gui.prb_control.formatters.invites.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.formatters.invites.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.formatters.invites.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.formatters.invites.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.formatters.invites.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.getQuestType (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isEnabled (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isFinished (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_METHOD → gui.prb_control.formatters.invites.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_PROPERTY → gui.prb_control.formatters.invites.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_PROPERTY → gui.prb_control.formatters.invites.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.prb_control.formatters.invites.IWinbackController — DECLARES_PROPERTY → gui.prb_control.formatters.invites.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.prb_control.formatters.invites.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.formatters.invites.InviteFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.InviteFormatter.getCtx (Runtime class dictionary)
- gui.prb_control.formatters.invites.InviteFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.InviteFormatter.getNote (Runtime class dictionary)
- gui.prb_control.formatters.invites.InviteFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.InviteFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.InviteFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites.PRB_INVITE_STATE — DECLARES_METHOD → gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromNewState (Runtime class dictionary)
- gui.prb_control.formatters.invites.PRB_INVITE_STATE — DECLARES_METHOD → gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromOldState (Runtime class dictionary)
- gui.prb_control.formatters.invites.PRB_INVITE_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbAutoInviteInfo.as_dict (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbAutoInviteInfo.getID (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbAutoInviteInfo.getTitle (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo — DECLARES_PROPERTY → gui.prb_control.formatters.invites.PrbAutoInviteInfo.prbAutoInvites (Runtime property descriptor)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo — INHERITS → gui.prb_control.formatters.invites._PrbInviteInfo (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter.getComment (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter — INHERITS → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter._getTitle (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getComment (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconName (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconPath (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getNote (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getState (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getTitle (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getWarning (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.updateTooltips (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_PROPERTY → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbDispatcher (Runtime property descriptor)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — DECLARES_PROPERTY → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbInvites (Runtime property descriptor)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter — INHERITS → gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbInviteTitleFormatter — DECLARES_METHOD → gui.prb_control.formatters.invites.PrbInviteTitleFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteTitleFormatter — INHERITS → gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites._PrbInviteInfo — DECLARES_METHOD → gui.prb_control.formatters.invites._PrbInviteInfo.as_dict (Runtime class dictionary)
- gui.prb_control.formatters.invites._PrbInviteInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites._PrbInvitePart — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.formatters.invites.prbAutoInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.formatters.invites.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.formatters.invites.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.formatters.invites — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.formatters.invites — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.formatters.invites — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.formatters.invites — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:58Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 102 relationships.
