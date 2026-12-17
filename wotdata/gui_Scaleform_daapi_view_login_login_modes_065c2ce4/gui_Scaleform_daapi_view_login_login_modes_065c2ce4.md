# gui.Scaleform.daapi.view.login.login_modes runtime API

- Module: gui.Scaleform.daapi.view.login.login_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:16Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.login.login_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CredentialsMode", 
    "GUI_SETTINGS", 
    "ILoginManager", 
    "SocialMode", 
    "SteamMode", 
    "WgcMode", 
    "absolute_import", 
    "base_mode", 
    "base_wgc_mode", 
    "createLoginMode", 
    "credentials_mode", 
    "dependency", 
    "social_mode", 
    "steam_mode", 
    "typing", 
    "wgc_mode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CredentialsMode__validateCredentials", 
    "doLogin", 
    "firstRun", 
    "isToken2", 
    "login", 
    "onPopulate", 
    "password", 
    "rememberPassVisible", 
    "rememberUser", 
    "resetToken", 
    "setRememberPassword", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode._CredentialsMode__validateCredentials

- Kind: method
- Signature: (userName, password, isToken2Login)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "userName", 
      "password", 
      "isToken2Login"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.doLogin

- Kind: method
- Signature: (self, userName, password, serverName, isSocialToken2Login)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "userName", 
      "password", 
      "serverName", 
      "isSocialToken2Login"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.isToken2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.login

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.password

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberPassVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberUser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.resetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.setRememberPassword

- Kind: method
- Signature: (self, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.updateForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/credentials_mode.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager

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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager", 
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

### gui.Scaleform.daapi.view.login.login_modes.SocialMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_SocialMode__getLogoutWarning", 
    "_SocialMode__getTooltipBody", 
    "_SocialMode__getTooltipHeader", 
    "_SocialMode__onLoginRejected", 
    "_SocialMode__setSocialDataList", 
    "_connectionMgr", 
    "changeAccount", 
    "destroy", 
    "doLogin", 
    "doSocialLogin", 
    "isToken2", 
    "login", 
    "onPopulate", 
    "password", 
    "rememberPassVisible", 
    "rememberUser", 
    "resetToken", 
    "setRememberPassword", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getLogoutWarning

- Kind: method
- Signature: (self, socialNetworkName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "socialNetworkName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipBody

- Kind: method
- Signature: (socialNetworkName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "socialNetworkName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipHeader

- Kind: method
- Signature: (socialNetworkName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "socialNetworkName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__onLoginRejected

- Kind: method
- Signature: (self, loginStatus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loginStatus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__setSocialDataList

- Kind: method
- Signature: (self, socialList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "socialList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.changeAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.doLogin

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.doSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.isToken2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.login

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.password

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberPassVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberUser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.resetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.setRememberPassword

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.updateForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/social_mode.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SteamMode__checkWgcAvailable", 
    "_SteamMode__gameplay", 
    "_SteamMode__onDialogCallback", 
    "_onWgcError", 
    "onPopulate", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__checkWgcAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/steam_mode.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__onDialogCallback

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/steam_mode.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode._onWgcError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/steam_mode.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode.onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/steam_mode.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode.updateForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/steam_mode.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_WgcMode__stop", 
    "_onWgcError", 
    "changeAccount", 
    "destroy", 
    "doLogin", 
    "doSocialLogin", 
    "login", 
    "onPopulate", 
    "skipRejectionError", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode._WgcMode__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode._onWgcError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.changeAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.doLogin

- Kind: method
- Signature: (self, userName, password, serverName, isSocialToken2Login)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "userName", 
      "password", 
      "serverName", 
      "isSocialToken2Login"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.doSocialLogin

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.login

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.skipRejectionError

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.updateForm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/login_modes/wgc_mode.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.login_modes.createLoginMode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode._CredentialsMode__validateCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.isToken2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.resetToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.setRememberPassword (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.password (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberPassVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberUser (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode — INHERITS → gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getPreference (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.stopWgc (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.servers (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getLogoutWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__onLoginRejected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__setSocialDataList (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.changeAccount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.doSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.isToken2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.resetToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.setRememberPassword (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SocialMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.SocialMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.SocialMode.password (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberPassVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberUser (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode — INHERITS → gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__checkWgcAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__onDialogCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SteamMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SteamMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.SteamMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode — INHERITS → gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode._WgcMode__stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.changeAccount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.doSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.skipRejectionError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_METHOD → gui.Scaleform.daapi.view.login.login_modes.WgcMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.login.login_modes.WgcMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode — INHERITS → gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → gui.Scaleform.daapi.view.login.login_modes.base_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → gui.Scaleform.daapi.view.login.login_modes.credentials_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → gui.Scaleform.daapi.view.login.login_modes.social_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → gui.Scaleform.daapi.view.login.login_modes.steam_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → gui.Scaleform.daapi.view.login.login_modes.wgc_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:16Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 79 relationships.
