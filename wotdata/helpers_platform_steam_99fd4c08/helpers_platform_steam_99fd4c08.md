# helpers.platform.steam runtime API

- Module: helpers.platform.steam
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:21Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### helpers.platform.steam

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BasePublishPlatform", 
    "Steam", 
    "SteamPublishPlatform", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### helpers.platform.steam.BasePublishPlatform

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

### helpers.platform.steam.BasePublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

### helpers.platform.steam.BasePublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

### helpers.platform.steam.BasePublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

### helpers.platform.steam.BasePublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

### helpers.platform.steam.SteamPublishPlatform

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

### helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onGameOverlayActivated

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

### helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onMicroTxnAuthorizationResponse

- Kind: method
- Signature: (self, _, orderID, authorized)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

### helpers.platform.steam.SteamPublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

### helpers.platform.steam.SteamPublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

### helpers.platform.steam.SteamPublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

### helpers.platform.steam.SteamPublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

### helpers.platform.steam.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.platform.steam._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.platform.steam.BasePublishPlatform — DECLARES_METHOD → helpers.platform.steam.BasePublishPlatform.fini (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform — DECLARES_METHOD → helpers.platform.steam.BasePublishPlatform.init (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform — DECLARES_METHOD → helpers.platform.steam.BasePublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform — DECLARES_METHOD → helpers.platform.steam.BasePublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform — INHERITS → skeletons.helpers.platform.IPublishPlatform (Runtime class __bases__)
- helpers.platform.steam.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onGameOverlayActivated (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onMicroTxnAuthorizationResponse (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.steam.SteamPublishPlatform.fini (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.steam.SteamPublishPlatform.init (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.steam.SteamPublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform — DECLARES_METHOD → helpers.platform.steam.SteamPublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform — INHERITS → helpers.platform.base.BasePublishPlatform (Runtime class __bases__)
- helpers.platform.steam — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.platform.steam — IMPORTS → Steam (Runtime module namespace reference)
- helpers.platform.steam — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:21Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
