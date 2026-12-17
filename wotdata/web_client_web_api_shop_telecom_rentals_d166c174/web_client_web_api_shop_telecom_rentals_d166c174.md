# web.client_web_api.shop.telecom_rentals runtime API

- Module: web.client_web_api.shop.telecom_rentals
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:25Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### web.client_web_api.shop.telecom_rentals

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "C2WHandler", 
    "ILobbyContext", 
    "PARTNERSHIP_BLOCKED_TOKEN_NAME", 
    "PARTNERSHIP_TOKEN_NAME", 
    "TELECOM_RENTALS_CONFIG", 
    "TelecomTokenEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

### web.client_web_api.shop.telecom_rentals.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.shop.telecom_rentals.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.telecom_rentals.C2WHandler"
}

### web.client_web_api.shop.telecom_rentals.ILobbyContext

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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext"
}

### web.client_web_api.shop.telecom_rentals.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext"
}

### web.client_web_api.shop.telecom_rentals.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.ILobbyContext", 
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

### web.client_web_api.shop.telecom_rentals.PARTNERSHIP_BLOCKED_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### web.client_web_api.shop.telecom_rentals.PARTNERSHIP_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### web.client_web_api.shop.telecom_rentals.TELECOM_RENTALS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TelecomTokenEventHandler__onServerSettingChanged", 
    "_TelecomTokenEventHandler__onTokensUpdate", 
    "_TelecomTokenEventHandler__sendNotify", 
    "_lobbyContext", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler._TelecomTokenEventHandler__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler._TelecomTokenEventHandler__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler._TelecomTokenEventHandler__sendNotify

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/shop/telecom_rentals.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "preventIdentical"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.shop.telecom_rentals.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.C2WHandler — DECLARES_PROPERTY → web.client_web_api.shop.telecom_rentals.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.shop.telecom_rentals.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.clear (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getBattlesCount (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getCredentials (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getGuiCtx (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getPeripheryName (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getRegionCode (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.getServerSettings (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.isAccountComplete (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.setAccountComplete (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.setCredentials (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.setServerSettings (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.update (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_PROPERTY → web.client_web_api.shop.telecom_rentals.ILobbyContext.collectUiStats (Runtime property descriptor)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — DECLARES_PROPERTY → web.client_web_api.shop.telecom_rentals.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- web.client_web_api.shop.telecom_rentals.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler._TelecomTokenEventHandler__onServerSettingChanged (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler._TelecomTokenEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler._TelecomTokenEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler — DECLARES_METHOD → web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler.init (Runtime class dictionary)
- web.client_web_api.shop.telecom_rentals.TelecomTokenEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.shop.telecom_rentals — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- web.client_web_api.shop.telecom_rentals — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:25Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 50 relationships.
