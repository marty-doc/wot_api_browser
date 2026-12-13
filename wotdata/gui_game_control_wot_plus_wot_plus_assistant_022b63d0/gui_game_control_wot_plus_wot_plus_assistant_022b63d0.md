# gui.game_control.wot_plus.wot_plus_assistant runtime API

- Module: gui.game_control.wot_plus.wot_plus_assistant
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:57Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.wot_plus_assistant

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "CrewAssistantCtrl", 
    "LAST_UPDATE_TIMESTAMP", 
    "OptionalDevicesAssistantCtrl", 
    "SupportedWotldaLoadoutType", 
    "WotPlusAssistant", 
    "WotldaRequester", 
    "WotldaResponse", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "registerAllowedPrebattleType", 
    "typing", 
    "wg_async"
  ]
}

### gui.game_control.wot_plus.wot_plus_assistant.AsyncReturn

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

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CREW_ASSIST_DATA_CHANGED", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_formEmptyResponse", 
    "_onConfigModelUpdated", 
    "_platoonCtrl", 
    "_wotPlusCtrl", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillLoadouts", 
    "getOrderSets", 
    "hasOrderSets", 
    "heatCache", 
    "isEnabled", 
    "refresh", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "validateOrderSets"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._formEmptyResponse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.deleteClientCacheFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.fillLoadouts

- Kind: method
- Signature: (self, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.getOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.hasOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.heatCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.remoteClientCacheUpdatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.validateOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.LAST_UPDATE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "OPT_DEVICE_ASSIST_DATA_CHANGED", 
    "_OptionalDevicesAssistantCtrl__isDataRetrievingAllowed", 
    "_OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged", 
    "_PREBATTLE_TYPES_TO_LOADOUT_TYPE", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_platoonCtrl", 
    "_sortOptDevicesPresets", 
    "_wotPlusCtrl", 
    "addSupportedBattleType", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillRemotePresets", 
    "getMostPopularLoadout", 
    "getPopularOptDevicesPresets", 
    "heatCache", 
    "prbEntity", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "stop", 
    "vehicleHasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._sortOptDevicesPresets

- Kind: method
- Signature: (self, vehicle, common, legendary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.addSupportedBattleType

- Kind: method
- Signature: (cls, battleType, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.deleteClientCacheFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.fillRemotePresets

- Kind: method
- Signature: (self, presets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getMostPopularLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.heatCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.vehicleHasLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType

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

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_LOADOUT_TYPES_TO_REQUEST", 
    "_fetchLoadouts", 
    "addLoadoutType", 
    "clear", 
    "clearWithCacheDelete", 
    "crewAssistant", 
    "destroy", 
    "heatCache", 
    "optDeviceAssistant", 
    "start", 
    "subscriptionValidated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant._fetchLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.addLoadoutType

- Kind: method
- Signature: (cls, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clearWithCacheDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.crewAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.heatCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.optDeviceAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.subscriptionValidated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester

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

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._getLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._requestLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getEasyTankEquipLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getSubscriptionLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse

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

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getLoadoutsByType

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.hasRequestFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isNotModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isServiceUnavailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.setException

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse"
}

### gui.game_control.wot_plus.wot_plus_assistant._logger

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

### gui.game_control.wot_plus.wot_plus_assistant.registerAllowedPrebattleType

- Kind: function
- Signature: (prbType, loadoutType)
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

- gui.game_control.wot_plus.wot_plus_assistant.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._formEmptyResponse (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.fillLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.getOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.hasOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.isEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.refresh (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.validateOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.CrewAssistantCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl._sortOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.addSupportedBattleType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.fillRemotePresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getMostPopularLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.vehicleHasLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.prbEntity (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.OptionalDevicesAssistantCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant._fetchLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.addLoadoutType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clear (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.clearWithCacheDelete (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.subscriptionValidated (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.crewAssistant (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant.optDeviceAssistant (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_assistant.WotPlusAssistant — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._getLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester._requestLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getEasyTankEquipLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester.getSubscriptionLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_assistant.WotldaResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_assistant — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_assistant — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_assistant — IMPORTS → typing (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_assistant — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:57Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 62 relationships.
