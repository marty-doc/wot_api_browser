# last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter runtime API

- Module: last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:20Z
- Symbols: 392
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "IItemsCache", 
    "ILSQuestsUICache", 
    "IVehicleFilter", 
    "LSVehiclesDailyPresenter", 
    "LS_VEHILCE_DAILY_QUEST", 
    "R", 
    "ServerEventAbstract", 
    "SimpleFormatTooltipView", 
    "Vehicle", 
    "VehicleDailyModel", 
    "VehiclesDailyModel", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_currentVehicle", 
    "getQuestDescription", 
    "last_stand_constants", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ILSQuestsUICache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_LSVehiclesDailyPresenter__fillVehicles", 
    "_LSVehiclesDailyPresenter__getDailyModel", 
    "_LSVehiclesDailyPresenter__getDailyQuest", 
    "_LSVehiclesDailyPresenter__itemsCache", 
    "_LSVehiclesDailyPresenter__onSyncQuestCompleted", 
    "_LSVehiclesDailyPresenter__onUpdateVehiclesProgress", 
    "_LSVehiclesDailyPresenter__updateCompletedVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "account", 
    "createToolTipContent", 
    "questsCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyModel

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onSyncQuestCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onUpdateVehiclesProgress

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__updateCompletedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LS_VEHILCE_DAILY_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_ServerEventAbstract__isForCurrentPeriphery", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_connectionMgr", 
    "_data", 
    "_getTokenSaleState", 
    "_groupID", 
    "_id", 
    "getActiveTimeIntervals", 
    "getBonuses", 
    "getData", 
    "getDescription", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFinishTimeRaw", 
    "getFinishTimeRawInUTC", 
    "getGroupID", 
    "getID", 
    "getIconID", 
    "getNearestActivityTimeLeft", 
    "getNotificationText", 
    "getParents", 
    "getParentsName", 
    "getPriority", 
    "getStartTime", 
    "getStartTimeLeft", 
    "getStartTimeRaw", 
    "getTimeFromStartTillNow", 
    "getType", 
    "getUserName", 
    "getUserType", 
    "getWeekDays", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompleted", 
    "isGuiDisabled", 
    "isHidden", 
    "isIGR", 
    "isOutOfDate", 
    "isRawAvailable", 
    "isShowedPostBattle", 
    "isStarted", 
    "isTokensOnSale", 
    "isTokensOnSaleDynamic", 
    "isValidVehicleCondition", 
    "setGroupID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._getTokenSaleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getActiveTimeIntervals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTimeRawInUTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getNearestActivityTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getNotificationText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getStartTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getStartTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getTimeFromStartTillNow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getWeekDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isOutOfDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isRawAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isShowedPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isTokensOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isTokensOnSaleDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isValidVehicleCondition

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.setGroupID

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView._onLoading

- Kind: method
- Signature: (self, header, body, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIsActive", 
    "setId", 
    "setIsActive"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.getIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.setIsActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDailyVehicles", 
    "getDailyVehiclesType", 
    "setDailyVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel.getDailyVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel.getDailyVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel.setDailyVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.getQuestDescription

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ILSQuestsUICache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.IVehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onUpdateVehiclesProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__updateCompletedVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter.account (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.LSVehiclesDailyPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._checkConditions (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getData (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getGroupID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getIconID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getParents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getParentsName (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getPriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getUserType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isIGR (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract.setGroupID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ServerEventAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.SimpleFormatTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.getIsActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel.setIsActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehicleDailyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel.getDailyVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel.getDailyVehiclesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel.setDailyVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.VehiclesDailyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.health (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.level (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.name (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.role (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.type (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter — IMPORTS → last_stand_common.last_stand_constants (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_daily_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:20Z | runtime_introspection | Read-only REPL inventory: 392 symbols and 392 relationships.
