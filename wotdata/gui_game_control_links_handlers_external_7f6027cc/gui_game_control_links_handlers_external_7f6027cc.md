# gui.game_control.links_handlers.external runtime API

- Module: gui.game_control.links_handlers.external
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:35Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.game_control.links_handlers.external

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AddPlatformTagLinksHandler", 
    "AddPlatformTagLinksToArgsUrlHandler", 
    "BigWorld", 
    "CheckHandleResult", 
    "DISTRIBUTION_PLATFORM", 
    "ILinksHandler", 
    "ILoginManager", 
    "LOG_CURRENT_EXCEPTION", 
    "OpenBrowserHandler", 
    "PremShopLinksForArgsUrlHandler", 
    "PremShopLinksHandler", 
    "_INGAME_SHOP_PARAM", 
    "_PATH_TO_CHECK_ARGS", 
    "_PLATFORM_PARAM", 
    "_URL_ARGS_TO_CHECK", 
    "_WOT_PLATFORM_PARAM", 
    "_getUrlsMapFromLinkArgs", 
    "_logger", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "parse_qs", 
    "shop_helpers", 
    "showShop", 
    "typing", 
    "urlparse", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AddPlatformTagLinksHandler__loginManager", 
    "_addPlatformParamToUrl", 
    "_getPlatform", 
    "_hasWotPlatformTags", 
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.OpenBrowserHandler"
  ]
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._addPlatformParamToUrl

- Kind: method
- Signature: (self, url, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._getPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._hasWotPlatformTags

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.checkHandle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.handle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_hasWotPlatformTags", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
  ]
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler._hasWotPlatformTags

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler.handle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.CheckHandleResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CheckHandleResult(handled, externalAllowed)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "externalAllowed", 
    "handled"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.links_handlers.external.CheckHandleResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult", 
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

### gui.game_control.links_handlers.external.CheckHandleResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CheckHandleResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult", 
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

### gui.game_control.links_handlers.external.CheckHandleResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CheckHandleResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult", 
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

### gui.game_control.links_handlers.external.CheckHandleResult.externalAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

### gui.game_control.links_handlers.external.CheckHandleResult.handled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

### gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHINA_360", 
    "EPIC", 
    "STEAM", 
    "WG", 
    "WIN_STORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.links_handlers.external.ILinksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.links_handlers.external.ILinksHandler.checkHandle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.ILinksHandler.handle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.ILoginManager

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

### gui.game_control.links_handlers.external.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

### gui.game_control.links_handlers.external.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

### gui.game_control.links_handlers.external.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

### gui.game_control.links_handlers.external.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager", 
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

### gui.game_control.links_handlers.external.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.OpenBrowserHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.ILinksHandler"
  ]
}

### gui.game_control.links_handlers.external.OpenBrowserHandler.checkHandle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.OpenBrowserHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.OpenBrowserHandler.handle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.OpenBrowserHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.PremShopLinksHandler"
  ]
}

### gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.checkHandle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.handle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.PremShopLinksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PremShopLinksHandler__getIngameShopArgs", 
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.ILinksHandler"
  ]
}

### gui.game_control.links_handlers.external.PremShopLinksHandler._PremShopLinksHandler__getIngameShopArgs

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.PremShopLinksHandler.checkHandle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.PremShopLinksHandler.handle

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external._INGAME_SHOP_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.links_handlers.external._PATH_TO_CHECK_ARGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.links_handlers.external._PLATFORM_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.links_handlers.external._WOT_PLATFORM_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.links_handlers.external._getUrlsMapFromLinkArgs

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/external.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external._logger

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

### gui.game_control.links_handlers.external.addParamsToUrlQuery

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "url", 
      "params", 
      "keepBlankValues"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/http/url_formatters.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.defaultdict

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

### gui.game_control.links_handlers.external.parse_qs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "qs", 
      "keep_blank_values", 
      "strict_parsing", 
      "max_num_fields"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.external.urlparse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "url", 
      "scheme", 
      "allow_fragments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.external.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.external.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._addPlatformParamToUrl (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._getPlatform (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._hasWotPlatformTags (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler — INHERITS → gui.game_control.links_handlers.external.OpenBrowserHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler._hasWotPlatformTags (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler — INHERITS → gui.game_control.links_handlers.external.AddPlatformTagLinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.CheckHandleResult — DECLARES_METHOD → gui.game_control.links_handlers.external.CheckHandleResult._asdict (Runtime class dictionary)
- gui.game_control.links_handlers.external.CheckHandleResult — DECLARES_METHOD → gui.game_control.links_handlers.external.CheckHandleResult._make (Runtime class dictionary)
- gui.game_control.links_handlers.external.CheckHandleResult — DECLARES_METHOD → gui.game_control.links_handlers.external.CheckHandleResult._replace (Runtime class dictionary)
- gui.game_control.links_handlers.external.CheckHandleResult — DECLARES_PROPERTY → gui.game_control.links_handlers.external.CheckHandleResult.externalAllowed (Runtime property descriptor)
- gui.game_control.links_handlers.external.CheckHandleResult — DECLARES_PROPERTY → gui.game_control.links_handlers.external.CheckHandleResult.handled (Runtime property descriptor)
- gui.game_control.links_handlers.external.CheckHandleResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.links_handlers.external.ILinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.ILinksHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.ILinksHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILinksHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.fini (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.getPreference (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.init (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.stopWgc (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.external.ILoginManager.writePreferences (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_PROPERTY → gui.game_control.links_handlers.external.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_PROPERTY → gui.game_control.links_handlers.external.ILoginManager.servers (Runtime property descriptor)
- gui.game_control.links_handlers.external.ILoginManager — DECLARES_PROPERTY → gui.game_control.links_handlers.external.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.game_control.links_handlers.external.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.external.OpenBrowserHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.OpenBrowserHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.OpenBrowserHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.OpenBrowserHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.OpenBrowserHandler — INHERITS → gui.game_control.links_handlers.external.ILinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler — INHERITS → gui.game_control.links_handlers.external.PremShopLinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.PremShopLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.PremShopLinksHandler._PremShopLinksHandler__getIngameShopArgs (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.PremShopLinksHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.external.PremShopLinksHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksHandler — INHERITS → gui.game_control.links_handlers.external.ILinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.links_handlers.external — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.links_handlers.external — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.links_handlers.external — IMPORTS → gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers (Runtime module namespace reference)
- gui.game_control.links_handlers.external — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.links_handlers.external — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.links_handlers.external — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:35Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 58 relationships.
