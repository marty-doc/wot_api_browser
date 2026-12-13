# gui.entitlements.tankmen_entitlements_cache runtime API

- Module: gui.entitlements.tankmen_entitlements_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:27Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.entitlements.tankmen_entitlements_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AgateGetInventoryEntitlementsCtx", 
    "BigWorld", 
    "Entitlement", 
    "Enum", 
    "IWebController", 
    "TankmenEntitlementsCache", 
    "_DELAY", 
    "_FilterKeys", 
    "_FilterOperators", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "partial", 
    "typing"
  ]
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AgateGetInventoryEntitlementsCtx__entitlementsFilter", 
    "_AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues", 
    "_FilterKeys", 
    "_FilterOperators", 
    "createFilterByCodes", 
    "createFilterByTags", 
    "getEntitlementsFilter", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues

- Kind: method
- Signature: (cls, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByCodes

- Kind: method
- Signature: (cls, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Entitlement(code, tags, amount)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "code", 
    "tags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Entitlement object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Entitlement object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement.amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

### gui.entitlements.tankmen_entitlements_cache.Entitlement.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

### gui.entitlements.tankmen_entitlements_cache.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.tankmen_entitlements_cache.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Enum"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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

### gui.entitlements.tankmen_entitlements_cache.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_TankmenEntitlementsCache__balanceCache", 
    "_TankmenEntitlementsCache__createEntitlementFromResponse", 
    "_TankmenEntitlementsCache__createFilter", 
    "_TankmenEntitlementsCache__createFilterByTags", 
    "_TankmenEntitlementsCache__isSyncing", 
    "_TankmenEntitlementsCache__request", 
    "_TankmenEntitlementsCache__web", 
    "clear", 
    "getBalance", 
    "update", 
    "updateWithDelay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.update

- Kind: method
- Signature: (self, entitlementsFilter, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.updateWithDelay

- Kind: method
- Signature: (self, filter, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

### gui.entitlements.tankmen_entitlements_cache._DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.entitlements.tankmen_entitlements_cache._FilterKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CODE", 
    "TAG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.entitlements.tankmen_entitlements_cache._FilterOperators

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EQ", 
    "IN", 
    "NEQ", 
    "NOT_IN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.entitlements.tankmen_entitlements_cache._logger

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

### gui.entitlements.tankmen_entitlements_cache.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.entitlements.tankmen_entitlements_cache.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.entitlements.tankmen_entitlements_cache.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByCodes (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByTags (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.Entitlement._asdict (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.Entitlement._make (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.Entitlement._replace (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — DECLARES_PROPERTY → gui.entitlements.tankmen_entitlements_cache.Entitlement.amount (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — DECLARES_PROPERTY → gui.entitlements.tankmen_entitlements_cache.Entitlement.code (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — DECLARES_PROPERTY → gui.entitlements.tankmen_entitlements_cache.Entitlement.tags (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.Entitlement — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.Enum — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.Enum._convert (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.addListener (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.changeState (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.fini (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getAccountProfile (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getClanCommonData (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDbID (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDossier (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getLimits (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getStateID (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.getWebRequester (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.init (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.invalidate (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.isAvailable (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.isEnabled (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.isLoggedOn (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.login (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.onStateUpdated (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.removeListener (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.requestUsers (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.resyncLogin (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.sendRequest (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.start (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.stop (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController — DECLARES_PROPERTY → gui.entitlements.tankmen_entitlements_cache.IWebController.isStarted (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__request (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.clear (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.getBalance (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.update (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — DECLARES_METHOD → gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.updateWithDelay (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache._FilterKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache._FilterOperators — INHERITS → enum.Enum (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.entitlements.tankmen_entitlements_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.entitlements.tankmen_entitlements_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.entitlements.tankmen_entitlements_cache — IMPORTS → logging (Runtime module namespace reference)
- gui.entitlements.tankmen_entitlements_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:27Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 63 relationships.
