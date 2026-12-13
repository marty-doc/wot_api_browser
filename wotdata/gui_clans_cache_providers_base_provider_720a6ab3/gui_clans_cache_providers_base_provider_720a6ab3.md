# gui.clans.cache_providers.base_provider runtime API

- Module: gui.clans.cache_providers.base_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:44Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### gui.clans.cache_providers.base_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ABCMeta", 
    "BaseProvider", 
    "CommonWebRequestCtx", 
    "Dict", 
    "DictObj", 
    "Enum", 
    "Event", 
    "IBaseProvider", 
    "IWebController", 
    "NamedTuple", 
    "Optional", 
    "RequestSettings", 
    "UpdatePeriodType", 
    "WebControllerStates", 
    "WgcgRequestResponse", 
    "_logger", 
    "abstractmethod", 
    "abstractproperty", 
    "adisp_process", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "time_utils", 
    "typing"
  ]
}

### gui.clans.cache_providers.base_provider.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### gui.clans.cache_providers.base_provider.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.ABCMeta"
}

### gui.clans.cache_providers.base_provider.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.ABCMeta"
}

### gui.clans.cache_providers.base_provider.BaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BaseProvider__isRequestingAvailable", 
    "_BaseProvider__webController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_dataNameContainer", 
    "_dataReceived", 
    "_fakeDataStorage", 
    "_getData", 
    "_getSettings", 
    "_getSettingsByDataName", 
    "_isEnabled", 
    "_requestData", 
    "_updateDataCache", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.IBaseProvider"
  ]
}

### gui.clans.cache_providers.base_provider.BaseProvider._BaseProvider__isRequestingAvailable

- Kind: method
- Signature: (settings, dataObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._dataNameContainer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._dataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._fakeDataStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._getData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._getSettingsByDataName

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider._updateDataCache

- Kind: method
- Signature: (self, dataName, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.BaseProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

### gui.clans.cache_providers.base_provider.Dict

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

### gui.clans.cache_providers.base_provider.DictObj

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.clans.cache_providers.base_provider.Enum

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

### gui.clans.cache_providers.base_provider.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.Enum"
}

### gui.clans.cache_providers.base_provider.IBaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.base_provider.IBaseProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IBaseProvider"
}

### gui.clans.cache_providers.base_provider.IBaseProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IBaseProvider"
}

### gui.clans.cache_providers.base_provider.IWebController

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

### gui.clans.cache_providers.base_provider.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

### gui.clans.cache_providers.base_provider.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.cache_providers.base_provider.RequestSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RequestSettings(context, isCached, updatePeriodType, updateKwargs)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "isCached", 
    "updateKwargs", 
    "updatePeriodType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.cache_providers.base_provider.RequestSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.RequestSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RequestSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.RequestSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RequestSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.RequestSettings.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.RequestSettings.isCached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.RequestSettings.updateKwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.RequestSettings.updatePeriodType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

### gui.clans.cache_providers.base_provider.UpdatePeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "BY_TIME", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.clans.cache_providers.base_provider.WebControllerStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.clone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.getDataByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.getHeaderByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.mergeData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

### gui.clans.cache_providers.base_provider._logger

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

### gui.clans.cache_providers.base_provider.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.cache_providers.base_provider.abstractproperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.clans.cache_providers.base_provider.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.cache_providers.base_provider.defaultdict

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
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.clans.cache_providers.base_provider.ABCMeta — DECLARES_METHOD → gui.clans.cache_providers.base_provider.ABCMeta._dump_registry (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.ABCMeta — DECLARES_METHOD → gui.clans.cache_providers.base_provider.ABCMeta.register (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._BaseProvider__isRequestingAvailable (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._getData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._getSettingsByDataName (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._requestData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider._updateDataCache (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.BaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.BaseProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.BaseProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.BaseProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.BaseProvider — INHERITS → gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — DECLARES_METHOD → gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.DictObj — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Enum — DECLARES_METHOD → gui.clans.cache_providers.base_provider.Enum._convert (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.IBaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IBaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IBaseProvider — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IBaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IBaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.addListener (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.changeState (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.fini (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getAccountProfile (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getClanCommonData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getClanDbID (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getClanDossier (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getLimits (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getStateID (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.getWebRequester (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.init (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.invalidate (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.isAvailable (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.isEnabled (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.isLoggedOn (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.login (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.onStateUpdated (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.removeListener (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.requestUsers (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.resyncLogin (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.sendRequest (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.start (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.stop (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_METHOD → gui.clans.cache_providers.base_provider.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.IWebController.isStarted (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.base_provider.RequestSettings._asdict (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.base_provider.RequestSettings._make (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.base_provider.RequestSettings._replace (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.RequestSettings.context (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.RequestSettings.isCached (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.RequestSettings.updateKwargs (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.base_provider.RequestSettings.updatePeriodType (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.UpdatePeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.WebControllerStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — DECLARES_METHOD → gui.clans.cache_providers.base_provider.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — DECLARES_METHOD → gui.clans.cache_providers.base_provider.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — DECLARES_METHOD → gui.clans.cache_providers.base_provider.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — DECLARES_METHOD → gui.clans.cache_providers.base_provider.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — DECLARES_METHOD → gui.clans.cache_providers.base_provider.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — DECLARES_METHOD → gui.clans.cache_providers.base_provider.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.abstractproperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.clans.cache_providers.base_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.cache_providers.base_provider — IMPORTS → Event (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider — IMPORTS → logging (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:33Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 86 relationships.
