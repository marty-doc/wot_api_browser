# helpers.platform runtime API

- Module: helpers.platform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:21Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### helpers.platform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BasePublishPlatform", 
    "ILoginManager", 
    "SteamPublishPlatform", 
    "WGC_PUBLICATION", 
    "_MAPPING", 
    "absolute_import", 
    "base", 
    "dependency", 
    "getPublishPlatform", 
    "steam", 
    "typing"
  ]
}

### helpers.platform.BasePublishPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BasePublishPlatform__eventMgr", 
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "skeletons.helpers.platform.IPublishPlatform"
  ]
}

### helpers.platform.BasePublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.BasePublishPlatform"
}

### helpers.platform.BasePublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.BasePublishPlatform"
}

### helpers.platform.BasePublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.BasePublishPlatform"
}

### helpers.platform.BasePublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.BasePublishPlatform"
}

### helpers.platform.ILoginManager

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

### helpers.platform.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.ILoginManager"
}

### helpers.platform.SteamPublishPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SteamPublishPlatform__onGameOverlayActivated", 
    "_SteamPublishPlatform__onMicroTxnAuthorizationResponse", 
    "fini", 
    "init", 
    "isConnected", 
    "isInited"
  ], 
  "bases": [
    "helpers.platform.base.BasePublishPlatform"
  ]
}

### helpers.platform.SteamPublishPlatform._SteamPublishPlatform__onGameOverlayActivated

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.SteamPublishPlatform"
}

### helpers.platform.SteamPublishPlatform._SteamPublishPlatform__onMicroTxnAuthorizationResponse

- Kind: method
- Signature: (self, _, orderID, authorized)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.SteamPublishPlatform"
}

### helpers.platform.SteamPublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.SteamPublishPlatform"
}

### helpers.platform.SteamPublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.SteamPublishPlatform"
}

### helpers.platform.SteamPublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.SteamPublishPlatform"
}

### helpers.platform.SteamPublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.SteamPublishPlatform"
}

### helpers.platform.WGC_PUBLICATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NAMES", 
    "WGC_360", 
    "WGC_PC", 
    "WGC_STEAM", 
    "WGC_UNKNOWN"
  ], 
  "bases": []
}

### helpers.platform.getPublishPlatform

- Kind: function
- Signature: (*args, **kwargs)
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

- helpers.platform.BasePublishPlatform — DECLARES_METHOD → helpers.platform.BasePublishPlatform.fini (Runtime class dictionary)
- helpers.platform.BasePublishPlatform — DECLARES_METHOD → helpers.platform.BasePublishPlatform.init (Runtime class dictionary)
- helpers.platform.BasePublishPlatform — DECLARES_METHOD → helpers.platform.BasePublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.BasePublishPlatform — DECLARES_METHOD → helpers.platform.BasePublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.BasePublishPlatform — INHERITS → skeletons.helpers.platform.IPublishPlatform (Runtime class __bases__)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.clearPreferences (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.clearToken2Preference (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.fini (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.getPreference (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.getWgcPublication (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.init (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.initiateLogin (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.initiateRelogin (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.stopWgc (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.tryWgcLogin (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_METHOD → helpers.platform.ILoginManager.writePreferences (Runtime class dictionary)
- helpers.platform.ILoginManager — DECLARES_PROPERTY → helpers.platform.ILoginManager.isWgcSteam (Runtime property descriptor)
- helpers.platform.ILoginManager — DECLARES_PROPERTY → helpers.platform.ILoginManager.servers (Runtime property descriptor)
- helpers.platform.ILoginManager — DECLARES_PROPERTY → helpers.platform.ILoginManager.wgcAvailable (Runtime property descriptor)
- helpers.platform.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.platform.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.SteamPublishPlatform._SteamPublishPlatform__onGameOverlayActivated (Runtime class dictionary)
- helpers.platform.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.SteamPublishPlatform._SteamPublishPlatform__onMicroTxnAuthorizationResponse (Runtime class dictionary)
- helpers.platform.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.SteamPublishPlatform.fini (Runtime class dictionary)
- helpers.platform.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.SteamPublishPlatform.init (Runtime class dictionary)
- helpers.platform.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.SteamPublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.SteamPublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.SteamPublishPlatform — INHERITS → helpers.platform.base.BasePublishPlatform (Runtime class __bases__)
- helpers.platform — IMPORTS → helpers.dependency (Runtime module namespace reference)
- helpers.platform — IMPORTS → helpers.platform.base (Runtime module namespace reference)
- helpers.platform — IMPORTS → helpers.platform.steam (Runtime module namespace reference)
- helpers.platform — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:21Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
