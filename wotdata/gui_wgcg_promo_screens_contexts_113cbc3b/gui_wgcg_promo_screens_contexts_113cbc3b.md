# gui.wgcg.promo_screens.contexts runtime API

- Module: gui.wgcg.promo_screens.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:15Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.wgcg.promo_screens.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BasePromoTeaserRequestCtx", 
    "CommonWebRequestCtx", 
    "ILoginManager", 
    "PromoDataParser", 
    "PromoGetTeaserRequestCtx", 
    "PromoGetUnreadCountRequestCtx", 
    "PromoSendActionLogCtx", 
    "PromoSendTeaserShownRequestCtx", 
    "TYPE_CHECKING", 
    "WebRequestDataType", 
    "dependency"
  ]
}

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BasePromoTeaserRequestCtx__loginManager", 
    "getAdditionalData", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.getAdditionalData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.promo_screens.contexts.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "email", 
      "password", 
      "serverName", 
      "isSocialToken2Login", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

### gui.wgcg.promo_screens.contexts.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

### gui.wgcg.promo_screens.contexts.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

### gui.wgcg.promo_screens.contexts.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoDataParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ALL_FIELDS_MAP", 
    "_BOOL_FIELDS", 
    "_DATA_FIELDS_MAP", 
    "_DATA_FIELD_NAME", 
    "_INT64_FIELDS", 
    "_INT_FIELDS", 
    "_PromoDataParser__abstractParse", 
    "_PromoDataParser__extractFromArray", 
    "_PromoDataParser__extractFromXML", 
    "parse", 
    "parseXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__abstractParse

- Kind: method
- Signature: (cls, data, extractor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "extractor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromArray

- Kind: method
- Signature: (data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromXML

- Kind: method
- Signature: (cls, data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoDataParser.parse

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoDataParser.parseXML

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAdditionalData", 
    "getDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getAdditionalData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCount", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

### gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getCount

- Kind: method
- Signature: (response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActionData", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getActionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPromoID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

### gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getPromoID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/contexts.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.promo_screens.contexts.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.wgcg.promo_screens.contexts.WebRequestDataType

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.getAdditionalData (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.fini (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.getPreference (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.init (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.stopWgc (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.ILoginManager.writePreferences (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_PROPERTY → gui.wgcg.promo_screens.contexts.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_PROPERTY → gui.wgcg.promo_screens.contexts.ILoginManager.servers (Runtime property descriptor)
- gui.wgcg.promo_screens.contexts.ILoginManager — DECLARES_PROPERTY → gui.wgcg.promo_screens.contexts.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.wgcg.promo_screens.contexts.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__abstractParse (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromArray (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromXML (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoDataParser.parse (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoDataParser.parseXML (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getAdditionalData (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx — INHERITS → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getCount (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx — INHERITS → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getActionData (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isCaching (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getPromoID (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx — DECLARES_METHOD → gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx — INHERITS → gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:15Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 60 relationships.
