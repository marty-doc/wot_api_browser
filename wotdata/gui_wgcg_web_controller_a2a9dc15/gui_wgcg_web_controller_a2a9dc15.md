# gui.wgcg.web_controller runtime API

- Module: gui.wgcg.web_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:32Z
- Symbols: 256
- Resources: 0

## Runtime symbols

### gui.wgcg.web_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "BigWorld", 
    "CLAN_APPLICATION_STATES", 
    "CLAN_DOSSIER_LIFE_TIME", 
    "CLAN_INVITE_STATES", 
    "CONST_CONTAINER", 
    "CachedValue", 
    "ClanCache", 
    "ClanFavouriteAttributesCtx", 
    "ClanGlobalMapStatsCtx", 
    "ClanInfoCtx", 
    "ClanMembersCtx", 
    "ClanRatingsCtx", 
    "GetClanAppsCount", 
    "GetClanInvitesCount", 
    "GetProvincesCtx", 
    "HofUserExcludeCtx", 
    "HofUserInfoCtx", 
    "HofUserRestoreCtx", 
    "ILobbyContext", 
    "IWebController", 
    "MyClanAccountProfile", 
    "ReprInjector", 
    "ResponseCodes", 
    "SYNC_KEYS", 
    "StrongholdInfoCtx", 
    "StrongholdStatisticsCtx", 
    "SystemMessages", 
    "UndefinedState", 
    "UserCache", 
    "WGNC_DATA_PROXY_TYPE", 
    "WebController", 
    "WebListeners", 
    "WebRequestDataType", 
    "_CACHE_KEYS", 
    "_CLAN_WGNC_NOTIFICATION_TYPES", 
    "_ClanDossier", 
    "_logger", 
    "_showError", 
    "adisp_async", 
    "adisp_process", 
    "clan_formatters", 
    "defaultdict", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "g_wgncEvents", 
    "items", 
    "logging"
  ]
}

### gui.wgcg.web_controller.CLAN_APPLICATION_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.web_controller.CLAN_DOSSIER_LIFE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgcg.web_controller.CLAN_INVITE_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.web_controller.CLAN_INVITE_STATES.isActive

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CLAN_INVITE_STATES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.CONST_CONTAINER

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

### gui.wgcg.web_controller.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER", 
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

### gui.wgcg.web_controller.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER", 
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

### gui.wgcg.web_controller.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER", 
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

### gui.wgcg.web_controller.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER", 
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

### gui.wgcg.web_controller.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER", 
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

### gui.wgcg.web_controller.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER", 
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

### gui.wgcg.web_controller.CachedValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_now", 
    "get", 
    "getCachedValue", 
    "isExpired", 
    "set", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller.CachedValue._now

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.CachedValue.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CachedValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defValue"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.CachedValue.getCachedValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.CachedValue.isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.CachedValue.set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CachedValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.CachedValue.sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "KEYS", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "set", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.wgcg.web_controller.ClanCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanCache.get

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanCache.set

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getClanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.web_controller.ClanInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanInfoCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanInfoCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanInfoCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanMembersCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.web_controller.ClanMembersCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanMembersCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanMembersCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanMembersCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanMembersCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanMembersCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanRatingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanIDs", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.web_controller.ClanRatingsCtx.getClanIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanRatingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetClanAppsCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanApplicationsCtx"
  ]
}

### gui.wgcg.web_controller.GetClanAppsCount.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetClanAppsCount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetClanAppsCount.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetClanAppsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetClanAppsCount.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetClanAppsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetClanInvitesCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanInvitesCtx"
  ]
}

### gui.wgcg.web_controller.GetClanInvitesCount.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetClanInvitesCount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetClanInvitesCount.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetClanInvitesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetClanInvitesCount.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetClanInvitesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetProvincesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.web_controller.GetProvincesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetProvincesCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetProvincesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.GetProvincesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.HofUserExcludeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.hof.contexts._BaseHofRequestCtx"
  ]
}

### gui.wgcg.web_controller.HofUserExcludeCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.HofUserExcludeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/contexts.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.HofUserInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.hof.contexts._BaseHofRequestCtx"
  ]
}

### gui.wgcg.web_controller.HofUserInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.HofUserInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/contexts.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.HofUserRestoreCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.hof.contexts._BaseHofRequestCtx"
  ]
}

### gui.wgcg.web_controller.HofUserRestoreCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.HofUserRestoreCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ILobbyContext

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

### gui.wgcg.web_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

### gui.wgcg.web_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

### gui.wgcg.web_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext", 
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

### gui.wgcg.web_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

### gui.wgcg.web_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.MyClanAccountProfile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "itemsCache", 
    "resyncBwInfo"
  ], 
  "bases": [
    "gui.clans.clan_account_profile.ClanAccountProfile"
  ]
}

### gui.wgcg.web_controller.MyClanAccountProfile.resyncBwInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.MyClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.ResponseCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller.SYNC_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "APPS", 
    "CLAN_INFO", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.web_controller.StrongholdInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.web_controller.StrongholdInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdStatisticsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.web_controller.StrongholdStatisticsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdStatisticsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdStatisticsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdStatisticsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.StrongholdStatisticsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.UndefinedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

### gui.wgcg.web_controller.UndefinedState._getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.UndefinedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.UserCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "requestUsers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller.UserCache.requestUsers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.UserCache", 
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

### gui.wgcg.web_controller.WGNC_DATA_PROXY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller.WebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_WebController__cleanDossiers", 
    "_WebController__onClanEnableChanged", 
    "_WebController__onClanInfoChanged", 
    "_WebController__onServerSettingChanged", 
    "_onClanCacheRead", 
    "_onClanMembersListChanged", 
    "_onProxyDataItemShowByDefault", 
    "changeState", 
    "clearClanCommonDataCache", 
    "compareStates", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getClanInfo", 
    "getLimits", 
    "getRequesterConfig", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "lobbyContext", 
    "login", 
    "onStateUpdated", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "simEnableClan", 
    "simEnableWGCG", 
    "simWGCGEnabled", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "gui.wgcg.subscriptions.WebListeners", 
    "skeletons.gui.web.IWebController"
  ]
}

### gui.wgcg.web_controller.WebController._WebController__cleanDossiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController._WebController__onClanEnableChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController._WebController__onClanInfoChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController._WebController__onServerSettingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController._onClanCacheRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController._onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController._onProxyDataItemShowByDefault

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.compareStates

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getAccessTokenData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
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

### gui.wgcg.web_controller.WebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getRequesterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.WebController"
}

### gui.wgcg.web_controller.WebController.login

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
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

### gui.wgcg.web_controller.WebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.requestUsers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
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

### gui.wgcg.web_controller.WebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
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

### gui.wgcg.web_controller.WebController.simEnableClan

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.simEnableWGCG

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.simWGCGEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "logout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebListeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addListener", 
    "getListenersIterator", 
    "notify"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.wgcg.web_controller.WebListeners.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/subscriptions.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebListeners.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebListeners", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/subscriptions.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebListeners.notify

- Kind: method
- Signature: (self, eventType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller.WebListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/subscriptions.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.web_controller._CACHE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "APPS", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.web_controller._ClanDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_ClanDossier__applicationHandler", 
    "_ClanDossier__cantResync", 
    "_ClanDossier__changeWebInfo", 
    "_ClanDossier__clanAppNotificationHandler", 
    "_ClanDossier__clanApplicationHandler", 
    "_ClanDossier__clanInviteCreatedNotificationHandler", 
    "_ClanDossier__clanInviteNotificationHandler", 
    "_ClanDossier__clanInvitesHandler", 
    "_ClanDossier__clanMembersNotificationHandler", 
    "_ClanDossier__createInvitesHandler", 
    "_ClanDossier__doRequest", 
    "_ClanDossier__requestClanRatings", 
    "canAcceptsJoinRequests", 
    "canIHandleClanInvites", 
    "fini", 
    "getAppsCount", 
    "getClanInfo", 
    "getDbID", 
    "getInvitesCount", 
    "getLimits", 
    "hasClanApplication", 
    "hasFreePlaces", 
    "isClanInviteSent", 
    "isClanValid", 
    "isMyClan", 
    "isSynced", 
    "processClanCache", 
    "processClanMembersListChange", 
    "processRequestResponse", 
    "processWgncNotification", 
    "requestApplicationsCount", 
    "requestClanInfo", 
    "requestClanRatings", 
    "requestFavouriteAttributes", 
    "requestGlobalMapStats", 
    "requestHofUserExclude", 
    "requestHofUserInfo", 
    "requestHofUserRestore", 
    "requestInvitationsCount", 
    "requestMembers", 
    "requestProvinces", 
    "requestStrongholdInfo", 
    "requestStrongholdStatistics", 
    "resync", 
    "resyncAppsCount", 
    "resyncClanInfo", 
    "resyncInvitesCount", 
    "updateClanCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__applicationHandler

- Kind: method
- Signature: (self, ctx, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__cantResync

- Kind: method
- Signature: (self, force, waitForSync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "waitForSync"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__changeWebInfo

- Kind: method
- Signature: (self, fieldName, value, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fieldName", 
      "value", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanAppNotificationHandler

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanApplicationHandler

- Kind: method
- Signature: (self, ctx, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteCreatedNotificationHandler

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteNotificationHandler

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInvitesHandler

- Kind: method
- Signature: (self, ctx, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanMembersNotificationHandler

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__createInvitesHandler

- Kind: method
- Signature: (self, ctx, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier._ClanDossier__doRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier._ClanDossier__requestClanRatings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.canAcceptsJoinRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.canIHandleClanInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.getAppsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.getInvitesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.hasClanApplication

- Kind: method
- Signature: (self, accountDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.hasFreePlaces

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.isClanInviteSent

- Kind: method
- Signature: (self, accountDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.isClanValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.isMyClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.isSynced

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.processClanCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.processClanMembersListChange

- Kind: method
- Signature: (self, memberIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.processRequestResponse

- Kind: method
- Signature: (self, ctx, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.processWgncNotification

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.requestApplicationsCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestClanInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestClanRatings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestFavouriteAttributes

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestGlobalMapStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestHofUserExclude

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestHofUserInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestHofUserRestore

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestInvitationsCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestMembers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestProvinces

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestStrongholdInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.requestStrongholdStatistics

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.resync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.resyncAppsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.resyncClanInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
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

### gui.wgcg.web_controller._ClanDossier.resyncInvitesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._ClanDossier.updateClanCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.web_controller._ClanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller._logger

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

### gui.wgcg.web_controller._showError

- Kind: function
- Signature: (result, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.web_controller.adisp_process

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

### gui.wgcg.web_controller.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.wgcg.web_controller.g_clientUpdateManager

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

### gui.wgcg.web_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.web_controller.CLAN_APPLICATION_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller.CLAN_INVITE_STATES — DECLARES_METHOD → gui.wgcg.web_controller.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.wgcg.web_controller.CLAN_INVITE_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.web_controller.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.web_controller.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.web_controller.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.web_controller.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.web_controller.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.web_controller.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.CachedValue — DECLARES_METHOD → gui.wgcg.web_controller.CachedValue._now (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue — DECLARES_METHOD → gui.wgcg.web_controller.CachedValue.get (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue — DECLARES_METHOD → gui.wgcg.web_controller.CachedValue.getCachedValue (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue — DECLARES_METHOD → gui.wgcg.web_controller.CachedValue.isExpired (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue — DECLARES_METHOD → gui.wgcg.web_controller.CachedValue.set (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue — DECLARES_METHOD → gui.wgcg.web_controller.CachedValue.sync (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.ClanCache — DECLARES_METHOD → gui.wgcg.web_controller.ClanCache._getCache (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache — DECLARES_METHOD → gui.wgcg.web_controller.ClanCache._setCache (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache — DECLARES_METHOD → gui.wgcg.web_controller.ClanCache.clear (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache — DECLARES_METHOD → gui.wgcg.web_controller.ClanCache.get (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache — DECLARES_METHOD → gui.wgcg.web_controller.ClanCache.set (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache — DECLARES_METHOD → gui.wgcg.web_controller.ClanCache.write (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getClanID (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanGlobalMapStatsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanInfoCtx.getFields (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanInfoCtx.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanMembersCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanMembersCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanMembersCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanMembersCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanMembersCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanMembersCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanMembersCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.web_controller.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.GetClanAppsCount — DECLARES_METHOD → gui.wgcg.web_controller.GetClanAppsCount.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanAppsCount — DECLARES_METHOD → gui.wgcg.web_controller.GetClanAppsCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanAppsCount — DECLARES_METHOD → gui.wgcg.web_controller.GetClanAppsCount.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanAppsCount — INHERITS → gui.wgcg.clan.contexts.ClanApplicationsCtx (Runtime class __bases__)
- gui.wgcg.web_controller.GetClanInvitesCount — DECLARES_METHOD → gui.wgcg.web_controller.GetClanInvitesCount.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanInvitesCount — DECLARES_METHOD → gui.wgcg.web_controller.GetClanInvitesCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanInvitesCount — DECLARES_METHOD → gui.wgcg.web_controller.GetClanInvitesCount.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanInvitesCount — INHERITS → gui.wgcg.clan.contexts.ClanInvitesCtx (Runtime class __bases__)
- gui.wgcg.web_controller.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.web_controller.GetProvincesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.web_controller.GetProvincesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.web_controller.GetProvincesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.web_controller.GetProvincesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserExcludeCtx — DECLARES_METHOD → gui.wgcg.web_controller.HofUserExcludeCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.HofUserExcludeCtx — INHERITS → gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.HofUserInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.HofUserInfoCtx — INHERITS → gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserRestoreCtx — DECLARES_METHOD → gui.wgcg.web_controller.HofUserRestoreCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.HofUserRestoreCtx — INHERITS → gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.update (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_METHOD → gui.wgcg.web_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_PROPERTY → gui.wgcg.web_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.wgcg.web_controller.ILobbyContext — DECLARES_PROPERTY → gui.wgcg.web_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.wgcg.web_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.addListener (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.changeState (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.fini (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getLimits (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getStateID (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.init (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.invalidate (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.login (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.removeListener (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.start (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.stop (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_METHOD → gui.wgcg.web_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController — DECLARES_PROPERTY → gui.wgcg.web_controller.IWebController.isStarted (Runtime property descriptor)
- gui.wgcg.web_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.MyClanAccountProfile — DECLARES_METHOD → gui.wgcg.web_controller.MyClanAccountProfile.resyncBwInfo (Runtime class dictionary)
- gui.wgcg.web_controller.MyClanAccountProfile — INHERITS → gui.clans.clan_account_profile.ClanAccountProfile (Runtime class __bases__)
- gui.wgcg.web_controller.ReprInjector — DECLARES_METHOD → gui.wgcg.web_controller.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.web_controller.ReprInjector — DECLARES_METHOD → gui.wgcg.web_controller.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.web_controller.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.ResponseCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.SYNC_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller.StrongholdInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdInfoCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdInfoCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdStatisticsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdStatisticsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdStatisticsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdStatisticsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.web_controller.StrongholdStatisticsCtx.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.UndefinedState — DECLARES_METHOD → gui.wgcg.web_controller.UndefinedState._getNextState (Runtime class dictionary)
- gui.wgcg.web_controller.UndefinedState — INHERITS → gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.web_controller.UserCache — DECLARES_METHOD → gui.wgcg.web_controller.UserCache.requestUsers (Runtime class dictionary)
- gui.wgcg.web_controller.UserCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.WGNC_DATA_PROXY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._WebController__cleanDossiers (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._WebController__onClanEnableChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._WebController__onClanInfoChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._WebController__onServerSettingChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._onClanCacheRead (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._onClanMembersListChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController._onProxyDataItemShowByDefault (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.changeState (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.compareStates (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.fini (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getAccountProfile (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getClanCommonData (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getClanDbID (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getClanDossier (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getLimits (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getRequesterConfig (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getStateID (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.getWebRequester (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.init (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.invalidate (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.isAvailable (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.isEnabled (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.isLoggedOn (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.login (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.onStateUpdated (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.requestUsers (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.resyncLogin (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.sendRequest (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.simEnableClan (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.simEnableWGCG (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.simWGCGEnabled (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.start (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.stop (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_METHOD → gui.wgcg.web_controller.WebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.WebController — DECLARES_PROPERTY → gui.wgcg.web_controller.WebController.isStarted (Runtime property descriptor)
- gui.wgcg.web_controller.WebController — INHERITS → gui.wgcg.subscriptions.WebListeners (Runtime class __bases__)
- gui.wgcg.web_controller.WebController — INHERITS → skeletons.gui.web.IWebController (Runtime class __bases__)
- gui.wgcg.web_controller.WebListeners — DECLARES_METHOD → gui.wgcg.web_controller.WebListeners.addListener (Runtime class dictionary)
- gui.wgcg.web_controller.WebListeners — DECLARES_METHOD → gui.wgcg.web_controller.WebListeners.getListenersIterator (Runtime class dictionary)
- gui.wgcg.web_controller.WebListeners — DECLARES_METHOD → gui.wgcg.web_controller.WebListeners.notify (Runtime class dictionary)
- gui.wgcg.web_controller.WebListeners — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.wgcg.web_controller.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller._CACHE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__applicationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__cantResync (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__changeWebInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__clanAppNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__clanApplicationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteCreatedNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInvitesHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__clanMembersNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__createInvitesHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__doRequest (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier._ClanDossier__requestClanRatings (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.canAcceptsJoinRequests (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.canIHandleClanInvites (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.fini (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.getAppsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.getClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.getDbID (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.getInvitesCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.getLimits (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.hasClanApplication (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.hasFreePlaces (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.isClanInviteSent (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.isClanValid (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.isMyClan (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.isSynced (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.processClanCache (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.processClanMembersListChange (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.processRequestResponse (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.processWgncNotification (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestApplicationsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestClanRatings (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestFavouriteAttributes (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestGlobalMapStats (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestHofUserExclude (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestHofUserInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestHofUserRestore (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestInvitationsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestMembers (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestProvinces (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestStrongholdInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.requestStrongholdStatistics (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.resync (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.resyncAppsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.resyncClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.resyncInvitesCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — DECLARES_METHOD → gui.wgcg.web_controller._ClanDossier.updateClanCache (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.wgcg.web_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.web_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.wgcg.web_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.wgcg.web_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.wgcg.web_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.wgcg.web_controller — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.wgcg.web_controller — IMPORTS → gui.clans.items (Runtime module namespace reference)
- gui.wgcg.web_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.wgcg.web_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:32Z | runtime_introspection | Read-only REPL inventory: 256 symbols and 258 relationships.
