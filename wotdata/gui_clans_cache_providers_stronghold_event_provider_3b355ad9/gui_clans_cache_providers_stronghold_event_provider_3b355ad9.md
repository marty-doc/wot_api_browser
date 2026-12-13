# gui.clans.cache_providers.stronghold_event_provider runtime API

- Module: gui.clans.cache_providers.stronghold_event_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:38Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.clans.cache_providers.stronghold_event_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseProvider", 
    "CLAN_ROLES", 
    "CONST_CONTAINER", 
    "RequestSettings", 
    "StrongholdEventProvider", 
    "StrongholdEventSettingsCtx", 
    "UpdatePeriodType", 
    "_DataNames", 
    "getStrongholdEventEnabled", 
    "time_utils", 
    "typing", 
    "weakref"
  ]
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider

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

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._BaseProvider__isRequestingAvailable

- Kind: method
- Signature: (settings, dataObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataNameContainer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._fakeDataStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettingsByDataName

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._updateDataCache

- Kind: method
- Signature: (self, dataName, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "FLAGS_TO_ROLES", 
    "JUNIOR", 
    "LEADER", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER", 
    "getFlagByRole", 
    "getRole"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getFlagByRole

- Kind: method
- Signature: (cls, memberRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES"
}

### gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getRole

- Kind: method
- Signature: (cls, memberFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES"
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings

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

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RequestSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RequestSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.isCached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updateKwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updatePeriodType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_dataNameContainer", 
    "_getSettings", 
    "_isEnabled", 
    "canUnfreezeVehicles", 
    "getSettings", 
    "isRunning", 
    "start"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.BaseProvider"
  ]
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._dataNameContainer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.canUnfreezeVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx"
}

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx"
}

### gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType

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

### gui.clans.cache_providers.stronghold_event_provider._DataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SETTINGS", 
    "_CONST_CONTAINER__keyByValue"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.cache_providers.stronghold_event_provider.getStrongholdEventEnabled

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

- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._BaseProvider__isRequestingAvailable (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getData (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettingsByDataName (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._requestData (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._updateDataCache (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.BaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.BaseProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider — INHERITS → gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getFlagByRole (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getRole (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.RequestSettings._asdict (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.RequestSettings._make (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.RequestSettings._replace (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.RequestSettings.context (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.RequestSettings.isCached (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updateKwargs (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updatePeriodType (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.canUnfreezeVehicles (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.getSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.isRunning (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider — INHERITS → gui.clans.cache_providers.base_provider.BaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getDataObj (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getRequestType (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx — DECLARES_METHOD → gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider._DataNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_event_provider — IMPORTS → typing (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_event_provider — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:38Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 48 relationships.
