# skeletons.gui.login_manager runtime API

- Module: skeletons.gui.login_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:01Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### skeletons.gui.login_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ILoginManager", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.login_manager.ILoginManager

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

### skeletons.gui.login_manager.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

### skeletons.gui.login_manager.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.clearPreferences (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.clearToken2Preference (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.fini (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.getPreference (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.getWgcPublication (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.init (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.initiateLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.initiateRelogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.stopWgc (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.tryWgcLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_METHOD → skeletons.gui.login_manager.ILoginManager.writePreferences (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager — DECLARES_PROPERTY → skeletons.gui.login_manager.ILoginManager.isWgcSteam (Runtime property descriptor)
- skeletons.gui.login_manager.ILoginManager — DECLARES_PROPERTY → skeletons.gui.login_manager.ILoginManager.servers (Runtime property descriptor)
- skeletons.gui.login_manager.ILoginManager — DECLARES_PROPERTY → skeletons.gui.login_manager.ILoginManager.wgcAvailable (Runtime property descriptor)
- skeletons.gui.login_manager.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.login_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:01Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 23 relationships.
