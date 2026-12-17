# gui.clans.cache_providers.clan_supply_provider runtime API

- Module: gui.clans.cache_providers.clan_supply_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:39Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.clans.cache_providers.clan_supply_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseProvider", 
    "ClanSupplyProvider", 
    "DataNames", 
    "EXAMPLE_DATA", 
    "Quest", 
    "QuestStatus", 
    "RequestSettings", 
    "UpdatePeriodType", 
    "WGNC_DATA_PROXY_TYPE", 
    "contexts", 
    "deepcopy", 
    "findFirst", 
    "g_wgncEvents", 
    "getClanSupplyEnabled", 
    "makeTupleByDict", 
    "time_utils", 
    "typing"
  ]
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._BaseProvider__isRequestingAvailable

- Kind: method
- Signature: (settings, dataObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settings", 
      "dataObj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataNameContainer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataName", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._fakeDataStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._getData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataName", 
      "useFake"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettingsByDataName

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._updateDataCache

- Kind: method
- Signature: (self, dataName, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataName", 
      "updater"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.BaseProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClanSupplyProvider__onProxyDataItemShow", 
    "_ClanSupplyProvider__questInfoUpdater", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_dataNameContainer", 
    "_dataReceived", 
    "_fakeDataStorage", 
    "_getSettings", 
    "_isEnabled", 
    "getProgressionProgress", 
    "getProgressionSettings", 
    "getQuestsInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.BaseProvider"
  ]
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__onProxyDataItemShow

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__questInfoUpdater

- Kind: method
- Signature: (cachedData, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cachedData", 
      "item"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataNameContainer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataName", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._fakeDataStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useFake"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useFake"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getQuestsInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useFake"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/clan_supply_provider.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.DataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.cache_providers.clan_supply_provider.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Quest(name, level, current_progress, required_progress, status, conditions, rewards)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditions", 
    "current_progress", 
    "level", 
    "name", 
    "required_progress", 
    "rewards", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.cache_providers.clan_supply_provider.Quest._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.Quest._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Quest object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.Quest._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Quest object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.clans.cache_providers.clan_supply_provider.Quest.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.Quest.current_progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.Quest.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.Quest.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.Quest.required_progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.Quest.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.Quest.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

### gui.clans.cache_providers.clan_supply_provider.QuestStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RequestSettings(context, isCached, updatePeriodType, updateKwargs)

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.clans.cache_providers.clan_supply_provider.RequestSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RequestSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RequestSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.isCached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.updateKwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.updatePeriodType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

### gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.clans.cache_providers.clan_supply_provider.WGNC_DATA_PROXY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.clan_supply_provider.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.clan_supply_provider.getClanSupplyEnabled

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

### gui.clans.cache_providers.clan_supply_provider.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._BaseProvider__isRequestingAvailable (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._getData (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettingsByDataName (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._requestData (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider._updateDataCache (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.BaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.BaseProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.BaseProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider — INHERITS → gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__onProxyDataItemShow (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__questInfoUpdater (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionProgress (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionSettings (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getQuestsInfo (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider — INHERITS → gui.clans.cache_providers.base_provider.BaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.DataNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.QuestStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.Quest._asdict (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.Quest._make (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.Quest._replace (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.conditions (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.current_progress (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.level (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.name (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.required_progress (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.rewards (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.Quest.status (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.RequestSettings._asdict (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.RequestSettings._make (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_METHOD → gui.clans.cache_providers.clan_supply_provider.RequestSettings._replace (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.RequestSettings.context (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.RequestSettings.isCached (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.RequestSettings.updateKwargs (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — DECLARES_PROPERTY → gui.clans.cache_providers.clan_supply_provider.RequestSettings.updatePeriodType (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.WGNC_DATA_PROXY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider — IMPORTS → gui.wgcg.clan_supply.contexts (Runtime module namespace reference)
- gui.clans.cache_providers.clan_supply_provider — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.clans.cache_providers.clan_supply_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:39Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 52 relationships.
