# gui.login runtime API

- Module: gui.login
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:22Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.login

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "ILoginManager", 
    "Manager", 
    "Preferences", 
    "Servers", 
    "getLoginManagerConfig", 
    "social_networks"
  ]
}

### gui.login.GUI_SETTINGS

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

### gui.login.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.login.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.ILoginManager"
}

### gui.login.getLoginManagerConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.fini (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.getPreference (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.init (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.stopWgc (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_METHOD → gui.login.ILoginManager.writePreferences (Runtime class dictionary)
- gui.login.ILoginManager — DECLARES_PROPERTY → gui.login.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.login.ILoginManager — DECLARES_PROPERTY → gui.login.ILoginManager.servers (Runtime property descriptor)
- gui.login.ILoginManager — DECLARES_PROPERTY → gui.login.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.login.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login — IMPORTS → gui.login.Manager (Runtime module namespace reference)
- gui.login — IMPORTS → gui.login.Preferences (Runtime module namespace reference)
- gui.login — IMPORTS → gui.login.Servers (Runtime module namespace reference)
- gui.login — IMPORTS → gui.login.social_networks (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:22Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 27 relationships.
