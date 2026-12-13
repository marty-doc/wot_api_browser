# gui.collection.entitlements_cache runtime API

- Module: gui.collection.entitlements_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:55Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.collection.entitlements_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AgateGetInventoryEntitlementsCtx", 
    "BigWorld", 
    "COLLECTIONS_TAG", 
    "COLLECTIONS_TAG_PREFIX", 
    "Entitlement", 
    "EntitlementsCache", 
    "IWebController", 
    "_INITIAL_ATTEMPTS_COUNT", 
    "_MAX_RETRY_ATTEMPTS", 
    "_RETRY_DELAY", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "partial", 
    "typing"
  ]
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx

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

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues

- Kind: method
- Signature: (cls, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByCodes

- Kind: method
- Signature: (cls, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

### gui.collection.entitlements_cache.COLLECTIONS_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.entitlements_cache.COLLECTIONS_TAG_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.collection.entitlements_cache.Entitlement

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

### gui.collection.entitlements_cache.Entitlement._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.Entitlement"
}

### gui.collection.entitlements_cache.Entitlement._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Entitlement object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.Entitlement"
}

### gui.collection.entitlements_cache.Entitlement._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Entitlement object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.Entitlement"
}

### gui.collection.entitlements_cache.Entitlement.amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.entitlements_cache.Entitlement"
}

### gui.collection.entitlements_cache.Entitlement.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.entitlements_cache.Entitlement"
}

### gui.collection.entitlements_cache.Entitlement.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.entitlements_cache.Entitlement"
}

### gui.collection.entitlements_cache.EntitlementsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_EntitlementsCache__balanceCache", 
    "_EntitlementsCache__clearAbsentEntitlements", 
    "_EntitlementsCache__clearPendingEntitlements", 
    "_EntitlementsCache__createEntitlementFromResponse", 
    "_EntitlementsCache__getPendingEntitlementTags", 
    "_EntitlementsCache__isInited", 
    "_EntitlementsCache__isSyncing", 
    "_EntitlementsCache__pendingEntitlementAttempts", 
    "_EntitlementsCache__processPendingEntitlements", 
    "_EntitlementsCache__request", 
    "_EntitlementsCache__retryCallback", 
    "_EntitlementsCache__web", 
    "clear", 
    "getBalance", 
    "getCollectionBalance", 
    "update", 
    "updateAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__clearAbsentEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__clearPendingEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__createEntitlementFromResponse

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__getPendingEntitlementTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__processPendingEntitlements

- Kind: method
- Signature: (self, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache.getCollectionBalance

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache.update

- Kind: method
- Signature: (self, entitlementCode, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.EntitlementsCache.updateAll

- Kind: method
- Signature: (self, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.EntitlementsCache"
}

### gui.collection.entitlements_cache.IWebController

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

### gui.collection.entitlements_cache.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.entitlements_cache.IWebController"
}

### gui.collection.entitlements_cache._INITIAL_ATTEMPTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.collection.entitlements_cache._MAX_RETRY_ATTEMPTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.collection.entitlements_cache._RETRY_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.collection.entitlements_cache._logger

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

### gui.collection.entitlements_cache.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.entitlements_cache.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.entitlements_cache.partial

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

- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByCodes (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByTags (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.collection.entitlements_cache.AgateGetInventoryEntitlementsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__clearAbsentEntitlements (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__clearPendingEntitlements (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__createEntitlementFromResponse (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__getPendingEntitlementTags (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__processPendingEntitlements (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache._EntitlementsCache__request (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache.clear (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache.getBalance (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache.getCollectionBalance (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache.update (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — DECLARES_METHOD → gui.collection.entitlements_cache.EntitlementsCache.updateAll (Runtime class dictionary)
- gui.collection.entitlements_cache.EntitlementsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.entitlements_cache.Entitlement — DECLARES_METHOD → gui.collection.entitlements_cache.Entitlement._asdict (Runtime class dictionary)
- gui.collection.entitlements_cache.Entitlement — DECLARES_METHOD → gui.collection.entitlements_cache.Entitlement._make (Runtime class dictionary)
- gui.collection.entitlements_cache.Entitlement — DECLARES_METHOD → gui.collection.entitlements_cache.Entitlement._replace (Runtime class dictionary)
- gui.collection.entitlements_cache.Entitlement — DECLARES_PROPERTY → gui.collection.entitlements_cache.Entitlement.amount (Runtime property descriptor)
- gui.collection.entitlements_cache.Entitlement — DECLARES_PROPERTY → gui.collection.entitlements_cache.Entitlement.code (Runtime property descriptor)
- gui.collection.entitlements_cache.Entitlement — DECLARES_PROPERTY → gui.collection.entitlements_cache.Entitlement.tags (Runtime property descriptor)
- gui.collection.entitlements_cache.Entitlement — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.addListener (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.changeState (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.fini (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getAccountProfile (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getClanCommonData (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getClanDbID (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getClanDossier (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getLimits (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getStateID (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.getWebRequester (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.init (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.invalidate (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.isAvailable (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.isEnabled (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.isLoggedOn (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.login (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.onStateUpdated (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.removeListener (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.requestUsers (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.resyncLogin (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.sendRequest (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.start (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.stop (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_METHOD → gui.collection.entitlements_cache.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.collection.entitlements_cache.IWebController — DECLARES_PROPERTY → gui.collection.entitlements_cache.IWebController.isStarted (Runtime property descriptor)
- gui.collection.entitlements_cache.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.entitlements_cache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.entitlements_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.entitlements_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.collection.entitlements_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.collection.entitlements_cache — IMPORTS → logging (Runtime module namespace reference)
- gui.collection.entitlements_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:55Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 62 relationships.
