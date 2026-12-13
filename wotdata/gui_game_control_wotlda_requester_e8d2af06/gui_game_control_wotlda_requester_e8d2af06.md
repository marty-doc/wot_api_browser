# gui.game_control.wotlda.requester runtime API

- Module: gui.game_control.wotlda.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:15Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### gui.game_control.wotlda.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AsyncReturn", 
    "BrokenPromiseError", 
    "Callable", 
    "Dict", 
    "EasyTankEquipCtx", 
    "GenericLoadoutAssistanceCtx", 
    "IWebController", 
    "LoadoutsAssistantCtx", 
    "Optional", 
    "QUARTER", 
    "Set", 
    "SupportedWotldaLoadoutType", 
    "TimeoutError", 
    "Tuple", 
    "WotldaRequester", 
    "WotldaResponse", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "delay", 
    "dependency", 
    "logging", 
    "partial", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.game_control.wotlda.requester.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.game_control.wotlda.requester.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.game_control.wotlda.requester.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.requester.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.game_control.wotlda.requester.EasyTankEquipCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LOADOUT_TYPES"
  ], 
  "bases": [
    "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx"
  ]
}

### gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addLoadoutTypes"
  ], 
  "bases": [
    "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx"
  ]
}

### gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx.addLoadoutTypes

- Kind: method
- Signature: (self, types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx"
}

### gui.game_control.wotlda.requester.IWebController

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

### gui.game_control.wotlda.requester.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LOADOUT_TYPES", 
    "getClientCacheUpdatedAt", 
    "getLoadoutTypes", 
    "getLoadoutTypesForRequest", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getClientCacheUpdatedAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypesForRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

### gui.game_control.wotlda.requester.QUARTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.wotlda.requester.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### gui.game_control.wotlda.requester.SupportedWotldaLoadoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.requester.TimeoutError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.game_control.wotlda.requester.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wotlda.requester.WotldaRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_REQUEST_RETRIES", 
    "_getLoadouts", 
    "_requestLoadouts", 
    "_webController", 
    "destroy", 
    "getEasyTankEquipLoadouts", 
    "getSubscriptionLoadouts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.requester.WotldaRequester._getLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

### gui.game_control.wotlda.requester.WotldaRequester._requestLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

### gui.game_control.wotlda.requester.WotldaRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

### gui.game_control.wotlda.requester.WotldaRequester.getEasyTankEquipLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

### gui.game_control.wotlda.requester.WotldaRequester.getSubscriptionLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

### gui.game_control.wotlda.requester.WotldaResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getData", 
    "getLoadoutsByType", 
    "getTimestamp", 
    "hasRequestFailed", 
    "isNotModified", 
    "isServiceUnavailable", 
    "isSuccess", 
    "setException"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.requester.WotldaResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.getLoadoutsByType

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.getTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.hasRequestFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.isNotModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.isServiceUnavailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester.WotldaResponse.setException

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

### gui.game_control.wotlda.requester._logger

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

### gui.game_control.wotlda.requester.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wotlda.requester.delay

- Kind: function
- Signature: (timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wotlda.requester.partial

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

### gui.game_control.wotlda.requester.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wotlda.requester.wg_await

- Kind: function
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

- gui.game_control.wotlda.requester.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.wotlda.requester.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.game_control.wotlda.requester.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- gui.game_control.wotlda.requester.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.wotlda.requester.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wotlda.requester.EasyTankEquipCtx — INHERITS → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx (Runtime class __bases__)
- gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx — DECLARES_METHOD → gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx.addLoadoutTypes (Runtime class dictionary)
- gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx — INHERITS → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx (Runtime class __bases__)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.addListener (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.changeState (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.fini (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.init (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.login (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.start (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.stop (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_METHOD → gui.game_control.wotlda.requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController — DECLARES_PROPERTY → gui.game_control.wotlda.requester.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.wotlda.requester.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx — DECLARES_METHOD → gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getClientCacheUpdatedAt (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx — DECLARES_METHOD → gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypes (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx — DECLARES_METHOD → gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypesForRequest (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx — DECLARES_METHOD → gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getRequestType (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx — DECLARES_METHOD → gui.game_control.wotlda.requester.LoadoutsAssistantCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.wotlda.requester.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- gui.game_control.wotlda.requester.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- gui.game_control.wotlda.requester.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.requester.TimeoutError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.game_control.wotlda.requester.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wotlda.requester.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaRequester._getLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaRequester._requestLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaRequester.destroy (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaRequester.getEasyTankEquipLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaRequester.getSubscriptionLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.requester.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wotlda.requester — IMPORTS → adisp (Runtime module namespace reference)
- gui.game_control.wotlda.requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.wotlda.requester — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:59Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 68 relationships.
