# gui.platform.catalog_service.controller runtime API

- Module: gui.platform.catalog_service.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:22Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### gui.platform.catalog_service.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "ILobbyContext", 
    "IPurchaseCache", 
    "PurchaseCache", 
    "TOKEN_ENTITLEMENT_PREFIX", 
    "WebDownloader", 
    "_DEFAULT_SYNC_TIMEOUT", 
    "_DisplayWays", 
    "_ProductExtraData", 
    "_PurchaseDescriptor", 
    "_PurchasePackage", 
    "_TokenDescriptor", 
    "_WORKERS_LIMIT", 
    "_getEmptyDescriptor", 
    "_logger", 
    "adisp", 
    "dependency", 
    "getLanguageCode", 
    "json", 
    "listitems", 
    "logging", 
    "namedtuple"
  ]
}

### gui.platform.catalog_service.controller.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.platform.catalog_service.controller.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.platform.catalog_service.controller.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.ILobbyContext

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

### gui.platform.catalog_service.controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

### gui.platform.catalog_service.controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

### gui.platform.catalog_service.controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext", 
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

### gui.platform.catalog_service.controller.IPurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.catalog_service.controller.IPurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.catalog_service.controller.PurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PurchaseCache__constructFullUrl", 
    "_PurchaseCache__lobbyContext", 
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
  ]
}

### gui.platform.catalog_service.controller.PurchaseCache._PurchaseCache__constructFullUrl

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.PurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.PurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.PurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.PurchaseCache.getProductCode

- Kind: method
- Signature: (self, metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "metaData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.PurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.PurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.catalog_service.controller.TOKEN_ENTITLEMENT_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.platform.catalog_service.controller.WebDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

### gui.platform.catalog_service.controller.WebDownloader._WebDownloader__onDownload

- Kind: method
- Signature: (self, url, callback, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "url", 
      "callback", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.WebDownloader.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.WebDownloader.download

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.WebDownloader.downloadLowPriority

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.WebDownloader.setPause

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.WebDownloader.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

### gui.platform.catalog_service.controller._DEFAULT_SYNC_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.platform.catalog_service.controller._DisplayWays

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_DisplayWays(showNotification, showAwardScreen)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "showAwardScreen", 
    "showNotification"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.platform.catalog_service.controller._DisplayWays._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._DisplayWays._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _DisplayWays object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._DisplayWays._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _DisplayWays object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.platform.catalog_service.controller._DisplayWays.showAwardScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

### gui.platform.catalog_service.controller._DisplayWays.showNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

### gui.platform.catalog_service.controller._ProductExtraData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EXTRA_ENTITLEMENTS", 
    "_MAX_ORDER_INDEX", 
    "_ProductExtraData__addItem", 
    "_ProductExtraData__getField", 
    "_SPECIAL_CURRENCIES", 
    "iterItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__addItem

- Kind: method
- Signature: (self, incomeOrder, incomeItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._ProductExtraData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "incomeOrder", 
      "incomeItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__getField

- Kind: method
- Signature: (self, target, key, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._ProductExtraData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "target", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._ProductExtraData.iterItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._ProductExtraData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PurchaseDescriptor__currencies", 
    "_PurchaseDescriptor__displayWays", 
    "_PurchaseDescriptor__entitlements", 
    "_PurchaseDescriptor__extractValue", 
    "_PurchaseDescriptor__getDataValueByName", 
    "_PurchaseDescriptor__getMetadataDisplayWays", 
    "_PurchaseDescriptor__getMetadataValueByName", 
    "_PurchaseDescriptor__iconID", 
    "_PurchaseDescriptor__isEntitlementsInvalid", 
    "_PurchaseDescriptor__mainAmount", 
    "_PurchaseDescriptor__metadataWot", 
    "_PurchaseDescriptor__productExtraData", 
    "_PurchaseDescriptor__productName", 
    "_PurchaseDescriptor__titleID", 
    "_PurchaseDescriptor__tokens", 
    "destroy", 
    "getDisplayWays", 
    "getEntitlements", 
    "getExtraData", 
    "getIconID", 
    "getMainAmount", 
    "getProductName", 
    "getTitleID", 
    "getTokenData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__extractValue

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getDataValueByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "targetSection", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataDisplayWays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataValueByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getDisplayWays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getExtraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getMainAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getProductName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getTitleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchaseDescriptor.getTokenData

- Kind: method
- Signature: (self, tID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PurchasePackage__clearDownloader", 
    "_PurchasePackage__clearTimeoutBwCbId", 
    "_PurchasePackage__notifyListeners", 
    "_PurchasePackage__onDescriptorLoaded", 
    "_PurchasePackage__onTimeout", 
    "_initDescriptor", 
    "destroy", 
    "getDescriptor", 
    "requestDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearDownloader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearTimeoutBwCbId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__notifyListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onDescriptorLoaded

- Kind: method
- Signature: (self, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage._initDescriptor

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._PurchasePackage.requestDescriptor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "180"
    ], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._TokenDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TokenDescriptor(imgSmall, imgBig, title, description)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "description", 
    "imgBig", 
    "imgSmall", 
    "title"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.platform.catalog_service.controller._TokenDescriptor._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._TokenDescriptor._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TokenDescriptor object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._TokenDescriptor._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TokenDescriptor object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.platform.catalog_service.controller._TokenDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

### gui.platform.catalog_service.controller._TokenDescriptor.imgBig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

### gui.platform.catalog_service.controller._TokenDescriptor.imgSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

### gui.platform.catalog_service.controller._TokenDescriptor.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

### gui.platform.catalog_service.controller._WORKERS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.platform.catalog_service.controller._getEmptyDescriptor

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller._logger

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

### gui.platform.catalog_service.controller.getLanguageCode

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/macroses.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.controller.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.catalog_service.controller.Currency — DECLARES_METHOD → gui.platform.catalog_service.controller.Currency.convertExternal (Runtime class dictionary)
- gui.platform.catalog_service.controller.Currency — DECLARES_METHOD → gui.platform.catalog_service.controller.Currency.currencyExternalName (Runtime class dictionary)
- gui.platform.catalog_service.controller.Currency — DECLARES_METHOD → gui.platform.catalog_service.controller.Currency.currencyInternalName (Runtime class dictionary)
- gui.platform.catalog_service.controller.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.update (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_METHOD → gui.platform.catalog_service.controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_PROPERTY → gui.platform.catalog_service.controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.catalog_service.controller.ILobbyContext — DECLARES_PROPERTY → gui.platform.catalog_service.controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.catalog_service.controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.IPurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.IPurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache._PurchaseCache__constructFullUrl (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.controller.PurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache — INHERITS → skeletons.gui.platform.catalog_service_controller.IPurchaseCache (Runtime class __bases__)
- gui.platform.catalog_service.controller.WebDownloader — DECLARES_METHOD → gui.platform.catalog_service.controller.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader — DECLARES_METHOD → gui.platform.catalog_service.controller.WebDownloader.close (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader — DECLARES_METHOD → gui.platform.catalog_service.controller.WebDownloader.download (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader — DECLARES_METHOD → gui.platform.catalog_service.controller.WebDownloader.downloadLowPriority (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader — DECLARES_METHOD → gui.platform.catalog_service.controller.WebDownloader.setPause (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader — DECLARES_PROPERTY → gui.platform.catalog_service.controller.WebDownloader.stopped (Runtime property descriptor)
- gui.platform.catalog_service.controller.WebDownloader — INHERITS → helpers.web.downloader.IDownloader (Runtime class __bases__)
- gui.platform.catalog_service.controller._DisplayWays — DECLARES_METHOD → gui.platform.catalog_service.controller._DisplayWays._asdict (Runtime class dictionary)
- gui.platform.catalog_service.controller._DisplayWays — DECLARES_METHOD → gui.platform.catalog_service.controller._DisplayWays._make (Runtime class dictionary)
- gui.platform.catalog_service.controller._DisplayWays — DECLARES_METHOD → gui.platform.catalog_service.controller._DisplayWays._replace (Runtime class dictionary)
- gui.platform.catalog_service.controller._DisplayWays — DECLARES_PROPERTY → gui.platform.catalog_service.controller._DisplayWays.showAwardScreen (Runtime property descriptor)
- gui.platform.catalog_service.controller._DisplayWays — DECLARES_PROPERTY → gui.platform.catalog_service.controller._DisplayWays.showNotification (Runtime property descriptor)
- gui.platform.catalog_service.controller._DisplayWays — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.platform.catalog_service.controller._ProductExtraData — DECLARES_METHOD → gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__addItem (Runtime class dictionary)
- gui.platform.catalog_service.controller._ProductExtraData — DECLARES_METHOD → gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__getField (Runtime class dictionary)
- gui.platform.catalog_service.controller._ProductExtraData — DECLARES_METHOD → gui.platform.catalog_service.controller._ProductExtraData.iterItems (Runtime class dictionary)
- gui.platform.catalog_service.controller._ProductExtraData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__extractValue (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getDataValueByName (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataDisplayWays (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataValueByName (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.destroy (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getDisplayWays (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getEntitlements (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getExtraData (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getIconID (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getMainAmount (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getProductName (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getTitleID (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchaseDescriptor.getTokenData (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearDownloader (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__notifyListeners (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onDescriptorLoaded (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onTimeout (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage._initDescriptor (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage.destroy (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage.getDescriptor (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — DECLARES_METHOD → gui.platform.catalog_service.controller._PurchasePackage.requestDescriptor (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._TokenDescriptor._asdict (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._TokenDescriptor._make (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_METHOD → gui.platform.catalog_service.controller._TokenDescriptor._replace (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_PROPERTY → gui.platform.catalog_service.controller._TokenDescriptor.description (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_PROPERTY → gui.platform.catalog_service.controller._TokenDescriptor.imgBig (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_PROPERTY → gui.platform.catalog_service.controller._TokenDescriptor.imgSmall (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor — DECLARES_PROPERTY → gui.platform.catalog_service.controller._TokenDescriptor.title (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.platform.catalog_service.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.catalog_service.controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.platform.catalog_service.controller — IMPORTS → adisp (Runtime module namespace reference)
- gui.platform.catalog_service.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.catalog_service.controller — IMPORTS → json (Runtime module namespace reference)
- gui.platform.catalog_service.controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:22Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 108 relationships.
