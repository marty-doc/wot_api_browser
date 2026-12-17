# gui.ranked_battles.ranked_helpers.web_season_provider runtime API

- Module: gui.ranked_battles.ranked_helpers.web_season_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:24Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_helpers.web_season_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "IWebController", 
    "ONE_MINUTE", 
    "RankedPositionCtx", 
    "RankedWebSeasonProvider", 
    "TOP_LEAGUE_ID", 
    "UNDEFINED_LEAGUE_ID", 
    "UNDEFINED_WEB_INFO", 
    "WebSeasonInfo", 
    "_LEAGUE_SYNC_TIME", 
    "_WEB_AVAILABLE_SYNC_TIME", 
    "_logger", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "time"
  ]
}

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController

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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/contexts.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RankedWebSeasonProvider__callbackID", 
    "_RankedWebSeasonProvider__fakeInfo", 
    "_RankedWebSeasonProvider__getInvokeDelay", 
    "_RankedWebSeasonProvider__invoke", 
    "_RankedWebSeasonProvider__isStarted", 
    "_RankedWebSeasonProvider__lastUpdateTime", 
    "_RankedWebSeasonProvider__webController", 
    "_RankedWebSeasonProvider__webSeasonInfo", 
    "_setFakeSeasonInfo", 
    "clear", 
    "isStarted", 
    "lastUpdateTime", 
    "onInfoUpdated", 
    "seasonInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._setFakeSeasonInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "league", 
      "position", 
      "isSprinter", 
      "isTop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.lastUpdateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.seasonInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.web_season_provider.TOP_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.UNDEFINED_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.UNDEFINED_WEB_INFO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "league", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "position", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "isSprinter", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isTop", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WebSeasonInfo(league, position, isSprinter, isTop)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSprinter", 
    "isTop", 
    "league", 
    "position"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WebSeasonInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WebSeasonInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo", 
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

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isSprinter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.league

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

### gui.ranked_battles.ranked_helpers.web_season_provider._LEAGUE_SYNC_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.web_season_provider._WEB_AVAILABLE_SYNC_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_helpers.web_season_provider._logger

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

### gui.ranked_battles.ranked_helpers.web_season_provider.adisp_process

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

### gui.ranked_battles.ranked_helpers.web_season_provider.namedtuple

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

- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.addListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.changeState (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccountProfile (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanCommonData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDbID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDossier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getLimits (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getStateID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getWebRequester (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.invalidate (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isLoggedOn (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.login (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.onStateUpdated (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.removeListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.requestUsers (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.resyncLogin (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.sendRequest (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.getRequestType (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isCaching (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isClanSyncRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._setFakeSeasonInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.clear (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.lastUpdateTime (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.seasonInfo (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isSprinter (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isTop (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.league (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.position (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.web_season_provider — EXPOSES_RUNTIME_INSTANCE → gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.web_season_provider — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider — IMPORTS → Event (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider — IMPORTS → constants (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider — IMPORTS → logging (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:24Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 59 relationships.
