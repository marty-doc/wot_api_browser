# web.web_client_api.social runtime API

- Module: web.web_client_api.social
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:42Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### web.web_client_api.social

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "Field", 
    "ILobbyContext", 
    "MessengerStorageDescriptor", 
    "MutualFriendsFindCriteria", 
    "SPA_ID_TYPES", 
    "SocialWebApi", 
    "USER_TAG", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "W2CSchema", 
    "_OnlineStatus", 
    "_PlayerStatusSchema", 
    "absolute_import", 
    "dependency", 
    "g_clanCache", 
    "getStatuses", 
    "isPlayerAccount", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.social.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.social.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.ILobbyContext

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

### web.web_client_api.social.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

### web.web_client_api.social.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.social.ILobbyContext"
}

### web.web_client_api.social.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.ILobbyContext", 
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

### web.web_client_api.social.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### web.web_client_api.social.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.MutualFriendsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.FriendsFindCriteria"
  ]
}

### web.web_client_api.social.MutualFriendsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.MutualFriendsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.SocialWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "friendsStatus", 
    "getHandlers", 
    "getPlayerInfo", 
    "isPlayerOnline", 
    "lobbyContext", 
    "usersStorage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.social.SocialWebApi.friendsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.SocialWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.social.SocialWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.SocialWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.SocialWebApi.getPlayerInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.SocialWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.social.SocialWebApi.isPlayerOnline

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.SocialWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.social.USER_TAG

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

### web.web_client_api.social.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.USER_TAG", 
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

### web.web_client_api.social.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.USER_TAG", 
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

### web.web_client_api.social.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.USER_TAG", 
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

### web.web_client_api.social.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.USER_TAG", 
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

### web.web_client_api.social.UsersInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.social.UsersInfoHelper.buildGuiUserData

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.fini

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getGuiUserData

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getGuiUserDataWithStatus

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getGuiUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "formatter", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getGuiUserRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userDbID", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getUserClanAbbrev

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getUserRating

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getUserRegionCode

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.getUserTags

- Kind: method
- Signature: (self, userID, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "igrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.onUserClanAbbrevsReceived

- Kind: method
- Signature: (self, abbrevs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "abbrevs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.onUserRatingsReceived

- Kind: method
- Signature: (self, ratings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ratings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersInfoHelper.syncUsersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### web.web_client_api.social.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.social.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.social._OnlineStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BUSY", 
    "OFFLINE", 
    "ONLINE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.social._PlayerStatusSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "player_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.social.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### web.web_client_api.social.getStatuses

- Kind: function
- Signature: (users)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "users"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/social/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.social.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.social.Field — DECLARES_METHOD → web.web_client_api.social.Field.hasType (Runtime class dictionary)
- web.web_client_api.social.Field — DECLARES_METHOD → web.web_client_api.social.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.social.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.clear (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getBattlesCount (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getCredentials (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getGuiCtx (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getPeripheryName (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getRegionCode (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.getServerSettings (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.isAccountComplete (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.setAccountComplete (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.setCredentials (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.setServerSettings (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.update (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_METHOD → web.web_client_api.social.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- web.web_client_api.social.ILobbyContext — DECLARES_PROPERTY → web.web_client_api.social.ILobbyContext.collectUiStats (Runtime property descriptor)
- web.web_client_api.social.ILobbyContext — DECLARES_PROPERTY → web.web_client_api.social.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- web.web_client_api.social.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.MessengerStorageDescriptor — DECLARES_METHOD → web.web_client_api.social.MessengerStorageDescriptor.get (Runtime class dictionary)
- web.web_client_api.social.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- web.web_client_api.social.MutualFriendsFindCriteria — DECLARES_METHOD → web.web_client_api.social.MutualFriendsFindCriteria.filter (Runtime class dictionary)
- web.web_client_api.social.MutualFriendsFindCriteria — INHERITS → messenger.proto.shared_find_criteria.FriendsFindCriteria (Runtime class __bases__)
- web.web_client_api.social.SocialWebApi — DECLARES_METHOD → web.web_client_api.social.SocialWebApi.friendsStatus (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi — DECLARES_METHOD → web.web_client_api.social.SocialWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi — DECLARES_METHOD → web.web_client_api.social.SocialWebApi.getPlayerInfo (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi — DECLARES_METHOD → web.web_client_api.social.SocialWebApi.isPlayerOnline (Runtime class dictionary)
- web.web_client_api.social.SocialWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.USER_TAG — DECLARES_METHOD → web.web_client_api.social.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG — DECLARES_METHOD → web.web_client_api.social.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG — DECLARES_METHOD → web.web_client_api.social.USER_TAG.filterSharedTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG — DECLARES_METHOD → web.web_client_api.social.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- web.web_client_api.social.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.clear (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.fini (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getContact (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getUserName (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getUserRating (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.getUserTags (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — DECLARES_METHOD → web.web_client_api.social.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- web.web_client_api.social.UsersInfoHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage._getCachedData (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage._getServerRevKey (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage._setCachedData (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.addEmptyGroup (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.addUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.all (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.clear (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.clearBreakers (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getCount (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getEmptyGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getGroupsDict (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getList (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getOpenedGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.getUserGuiType (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.isClanMember (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.isGroupEmpty (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.isGroupExists (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.markAsBreaker (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.reduce (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.removeTags (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.removeUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.setClanMembersList (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.setOpenedGroups (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.setUser (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — DECLARES_METHOD → web.web_client_api.social.UsersStorage.switch (Runtime class dictionary)
- web.web_client_api.social.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- web.web_client_api.social.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.social._OnlineStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.social._PlayerStatusSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.social — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- web.web_client_api.social — IMPORTS → BigWorld (Runtime module namespace reference)
- web.web_client_api.social — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:42Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 106 relationships.
