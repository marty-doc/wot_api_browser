# gui.login.social_networks.Manager runtime API

- Module: gui.login.social_networks.Manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:37Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.login.social_networks.Manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "CONNECTION_METHOD", 
    "CredentialsLoginManager", 
    "GUI_SETTINGS", 
    "Manager", 
    "SOCIAL_NETWORKS", 
    "WebBridge"
  ]
}

### gui.login.social_networks.Manager.CONNECTION_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BASIC", 
    "TOKEN", 
    "TOKEN2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.social_networks.Manager.CredentialsLoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_Manager__dumpUserName", 
    "_Manager__onServerSettingsChanged", 
    "_getHost", 
    "_onLoggedOn", 
    "_onRejected", 
    "_onWGCInitiated", 
    "_showSecurityMessage", 
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "connectionMgr", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "lobbyContext", 
    "removeOnWgcErrorListener", 
    "servers", 
    "settingsCore", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "skeletons.gui.login_manager.ILoginManager"
  ]
}

### gui.login.social_networks.Manager.CredentialsLoginManager._Manager__dumpUserName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager._Manager__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager._getHost

- Kind: method
- Signature: (self, authMethod, hostName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "authMethod", 
      "hostName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager._onLoggedOn

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "responseData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager._onRejected

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager._onWGCInitiated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager._showSecurityMessage

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "responseData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

### gui.login.social_networks.Manager.CredentialsLoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

### gui.login.social_networks.Manager.CredentialsLoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

### gui.login.social_networks.Manager.CredentialsLoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.CredentialsLoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Manager.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.login.social_networks.Manager.Manager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "getAvailableSocialNetworks", 
    "init", 
    "initiateSocialLogin"
  ], 
  "bases": [
    "gui.login.Manager.Manager"
  ]
}

### gui.login.social_networks.Manager.Manager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.Manager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.Manager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.Manager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.Manager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.Manager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.Manager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.Manager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.SOCIAL_NETWORKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FACEBOOK", 
    "GOOGLE", 
    "NAVER", 
    "ODNOKLASSNIKI", 
    "TWITTER", 
    "VKONTAKTE", 
    "WGNI", 
    "YAHOO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.social_networks.Manager.WebBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_WebBridge__finiDataServer", 
    "_WebBridge__getWgniBaseURL", 
    "_WebBridge__getWgniParams", 
    "_WebBridge__initDataServer", 
    "_WebBridge__onDataServerReceivedData", 
    "connectionMgr", 
    "fini", 
    "initiateLogin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.social_networks.Manager.WebBridge._WebBridge__finiDataServer

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniBaseURL

- Kind: method
- Signature: (isRegistration=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniParams

- Kind: method
- Signature: (self, isExternal, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isExternal", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.WebBridge._WebBridge__initDataServer

- Kind: method
- Signature: (self, enableEncryption)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enableEncryption"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.WebBridge._WebBridge__onDataServerReceivedData

- Kind: method
- Signature: (self, token, spaID, socialNetwork)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "token", 
      "spaID", 
      "socialNetwork"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.WebBridge.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.WebBridge.initiateLogin

- Kind: method
- Signature: (self, loginParams, isExternal, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager.WebBridge", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "loginParams", 
      "isExternal", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/WebBridge.py", 
    "first_line": 50, 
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

- gui.login.social_networks.Manager.CONNECTION_METHOD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._Manager__dumpUserName (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._Manager__onServerSettingsChanged (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._getHost (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._onLoggedOn (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._onRejected (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._onWGCInitiated (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager._showSecurityMessage (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.clearPreferences (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.clearToken2Preference (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.fini (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.getPreference (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.getWgcPublication (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.init (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.initiateLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.initiateRelogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.stopWgc (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.tryWgcLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_METHOD → gui.login.social_networks.Manager.CredentialsLoginManager.writePreferences (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_PROPERTY → gui.login.social_networks.Manager.CredentialsLoginManager.isWgcSteam (Runtime property descriptor)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_PROPERTY → gui.login.social_networks.Manager.CredentialsLoginManager.servers (Runtime property descriptor)
- gui.login.social_networks.Manager.CredentialsLoginManager — DECLARES_PROPERTY → gui.login.social_networks.Manager.CredentialsLoginManager.wgcAvailable (Runtime property descriptor)
- gui.login.social_networks.Manager.CredentialsLoginManager — INHERITS → skeletons.gui.login_manager.ILoginManager (Runtime class __bases__)
- gui.login.social_networks.Manager.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.Manager.fini (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.Manager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.Manager.init (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.Manager.initiateSocialLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager — INHERITS → gui.login.Manager.Manager (Runtime class __bases__)
- gui.login.social_networks.Manager.SOCIAL_NETWORKS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge._WebBridge__finiDataServer (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniBaseURL (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniParams (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge._WebBridge__initDataServer (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge._WebBridge__onDataServerReceivedData (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge.fini (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — DECLARES_METHOD → gui.login.social_networks.Manager.WebBridge.initiateLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.Manager — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.social_networks.Manager — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:37Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
