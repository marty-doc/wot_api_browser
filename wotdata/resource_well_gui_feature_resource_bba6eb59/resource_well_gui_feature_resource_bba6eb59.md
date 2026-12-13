# resource_well.gui.feature.resource runtime API

- Module: resource_well.gui.feature.resource
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:36Z
- Symbols: 135
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.resource

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BlueprintResource", 
    "BlueprintTypes", 
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "CurrencyResource", 
    "IItemsCache", 
    "IResourceWellController", 
    "IntelligenceBlueprintResource", 
    "NONE_NATION_NAME", 
    "NationalBlueprintResource", 
    "OrderedDict", 
    "Resource", 
    "ResourceType", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "_CURRENCY_TOOLTIPS", 
    "_INTELLIGENCE_BLUEPRINT", 
    "_RESOURCE_FACTORIES", 
    "_blueprintResourceFactory", 
    "_currencyResourceFactory", 
    "absolute_import", 
    "createTooltipData", 
    "dependency", 
    "findFirst", 
    "getFragmentNationID", 
    "getFragmentType", 
    "getSorterByResourceType", 
    "iteritems", 
    "itervalues", 
    "makeIntelligenceCD", 
    "makeNationalCD", 
    "mergeResources", 
    "nations", 
    "processLoadingResources", 
    "processResourcesConfig", 
    "sortByResourceType", 
    "splitResourcesByType", 
    "str", 
    "typing"
  ]
}

### resource_well.gui.feature.resource.BlueprintResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getTooltipSpecialArgs", 
    "inventoryCount", 
    "name", 
    "nation", 
    "tooltip"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.Resource"
  ]
}

### resource_well.gui.feature.resource.BlueprintResource._getTooltipSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

### resource_well.gui.feature.resource.BlueprintResource.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

### resource_well.gui.feature.resource.BlueprintResource.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

### resource_well.gui.feature.resource.BlueprintResource.nation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

### resource_well.gui.feature.resource.BlueprintResource.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

### resource_well.gui.feature.resource.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### resource_well.gui.feature.resource.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.resource.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### resource_well.gui.feature.resource.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.Currency"
}

### resource_well.gui.feature.resource.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.Currency"
}

### resource_well.gui.feature.resource.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.Currency"
}

### resource_well.gui.feature.resource.CurrencyResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "inventoryCount", 
    "tooltip"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.Resource"
  ]
}

### resource_well.gui.feature.resource.CurrencyResource.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.CurrencyResource"
}

### resource_well.gui.feature.resource.CurrencyResource.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.CurrencyResource"
}

### resource_well.gui.feature.resource.IItemsCache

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

### resource_well.gui.feature.resource.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

### resource_well.gui.feature.resource.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.feature.resource.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

### resource_well.gui.feature.resource.IntelligenceBlueprintResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTooltipSpecialArgs", 
    "inventoryCount"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.BlueprintResource"
  ]
}

### resource_well.gui.feature.resource.IntelligenceBlueprintResource._getTooltipSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.IntelligenceBlueprintResource"
}

### resource_well.gui.feature.resource.IntelligenceBlueprintResource.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IntelligenceBlueprintResource"
}

### resource_well.gui.feature.resource.NONE_NATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.resource.NationalBlueprintResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NationalBlueprintResource__getNation", 
    "_getTooltipSpecialArgs", 
    "inventoryCount", 
    "nation"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.BlueprintResource"
  ]
}

### resource_well.gui.feature.resource.NationalBlueprintResource._NationalBlueprintResource__getNation

- Kind: method
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

### resource_well.gui.feature.resource.NationalBlueprintResource._getTooltipSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

### resource_well.gui.feature.resource.NationalBlueprintResource.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

### resource_well.gui.feature.resource.NationalBlueprintResource.nation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

### resource_well.gui.feature.resource.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### resource_well.gui.feature.resource.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

### resource_well.gui.feature.resource.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_itemsCache", 
    "_resourceWell", 
    "balance", 
    "guiName", 
    "inventoryCount", 
    "limit", 
    "name", 
    "rate", 
    "tooltip", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.resource.Resource.balance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.guiName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.limit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.rate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.Resource.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

### resource_well.gui.feature.resource.ResourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BLUEPRINTS", 
    "CURRENCY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getMember"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.feature.resource.ResourceType.getMember

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.ResourceType"
}

### resource_well.gui.feature.resource.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### resource_well.gui.feature.resource.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### resource_well.gui.feature.resource.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

### resource_well.gui.feature.resource._INTELLIGENCE_BLUEPRINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.resource._blueprintResourceFactory

- Kind: function
- Signature: (resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource._currencyResourceFactory

- Kind: function
- Signature: (resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.getFragmentNationID

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.getSorterByResourceType

- Kind: function
- Signature: (resourceType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.makeIntelligenceCD

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.makeNationalCD

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.mergeResources

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.processLoadingResources

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.processResourcesConfig

- Kind: function
- Signature: (resourcesConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.sortByResourceType

- Kind: function
- Signature: (resourceType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.splitResourcesByType

- Kind: function
- Signature: (resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resource.str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### resource_well.gui.feature.resource.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

### resource_well.gui.feature.resource.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resource.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.gui.feature.resource.BlueprintResource — DECLARES_METHOD → resource_well.gui.feature.resource.BlueprintResource._getTooltipSpecialArgs (Runtime class dictionary)
- resource_well.gui.feature.resource.BlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.BlueprintResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.BlueprintResource.name (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.BlueprintResource.nation (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.BlueprintResource.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource — INHERITS → resource_well.gui.feature.resource.Resource (Runtime class __bases__)
- resource_well.gui.feature.resource.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource.CurrencyResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.CurrencyResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.CurrencyResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.CurrencyResource.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.CurrencyResource — INHERITS → resource_well.gui.feature.resource.Resource (Runtime class __bases__)
- resource_well.gui.feature.resource.Currency — DECLARES_METHOD → resource_well.gui.feature.resource.Currency.convertExternal (Runtime class dictionary)
- resource_well.gui.feature.resource.Currency — DECLARES_METHOD → resource_well.gui.feature.resource.Currency.currencyExternalName (Runtime class dictionary)
- resource_well.gui.feature.resource.Currency — DECLARES_METHOD → resource_well.gui.feature.resource.Currency.currencyInternalName (Runtime class dictionary)
- resource_well.gui.feature.resource.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource.IItemsCache.fini (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource.IItemsCache.init (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource.IItemsCache.onDisconnected (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_METHOD → resource_well.gui.feature.resource.IItemsCache.update (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_PROPERTY → resource_well.gui.feature.resource.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_PROPERTY → resource_well.gui.feature.resource.IItemsCache.items (Runtime property descriptor)
- resource_well.gui.feature.resource.IItemsCache — DECLARES_PROPERTY → resource_well.gui.feature.resource.IItemsCache.waitForSync (Runtime property descriptor)
- resource_well.gui.feature.resource.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.resource.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.feature.resource.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.feature.resource.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.feature.resource.IntelligenceBlueprintResource — DECLARES_METHOD → resource_well.gui.feature.resource.IntelligenceBlueprintResource._getTooltipSpecialArgs (Runtime class dictionary)
- resource_well.gui.feature.resource.IntelligenceBlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.IntelligenceBlueprintResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.IntelligenceBlueprintResource — INHERITS → resource_well.gui.feature.resource.BlueprintResource (Runtime class __bases__)
- resource_well.gui.feature.resource.NationalBlueprintResource — DECLARES_METHOD → resource_well.gui.feature.resource.NationalBlueprintResource._NationalBlueprintResource__getNation (Runtime class dictionary)
- resource_well.gui.feature.resource.NationalBlueprintResource — DECLARES_METHOD → resource_well.gui.feature.resource.NationalBlueprintResource._getTooltipSpecialArgs (Runtime class dictionary)
- resource_well.gui.feature.resource.NationalBlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.NationalBlueprintResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.NationalBlueprintResource — DECLARES_PROPERTY → resource_well.gui.feature.resource.NationalBlueprintResource.nation (Runtime property descriptor)
- resource_well.gui.feature.resource.NationalBlueprintResource — INHERITS → resource_well.gui.feature.resource.BlueprintResource (Runtime class __bases__)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.clear (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.copy (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.fromkeys (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.items (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.iteritems (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.iterkeys (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.itervalues (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.keys (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.move_to_end (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.pop (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.popitem (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.setdefault (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.update (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — DECLARES_METHOD → resource_well.gui.feature.resource.OrderedDict.values (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- resource_well.gui.feature.resource.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- resource_well.gui.feature.resource.ResourceType — DECLARES_METHOD → resource_well.gui.feature.resource.ResourceType.getMember (Runtime class dictionary)
- resource_well.gui.feature.resource.ResourceType — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.balance (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.guiName (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.limit (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.name (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.rate (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — DECLARES_PROPERTY → resource_well.gui.feature.resource.Resource.type (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource.TooltipData — DECLARES_METHOD → resource_well.gui.feature.resource.TooltipData._asdict (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData — DECLARES_METHOD → resource_well.gui.feature.resource.TooltipData._make (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData — DECLARES_METHOD → resource_well.gui.feature.resource.TooltipData._replace (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData — DECLARES_PROPERTY → resource_well.gui.feature.resource.TooltipData.isSpecial (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData — DECLARES_PROPERTY → resource_well.gui.feature.resource.TooltipData.isWulfTooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData — DECLARES_PROPERTY → resource_well.gui.feature.resource.TooltipData.specialAlias (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData — DECLARES_PROPERTY → resource_well.gui.feature.resource.TooltipData.specialArgs (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData — DECLARES_PROPERTY → resource_well.gui.feature.resource.TooltipData.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.decode (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.encode (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.endswith (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.find (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.format_map (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.index (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.isidentifier (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.isprintable (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.join (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.maketrans (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.partition (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.replace (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.rfind (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.rpartition (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.rsplit (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.split (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.splitlines (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.startswith (Runtime class dictionary)
- resource_well.gui.feature.resource.str — DECLARES_METHOD → resource_well.gui.feature.resource.str.translate (Runtime class dictionary)
- resource_well.gui.feature.resource.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- resource_well.gui.feature.resource — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- resource_well.gui.feature.resource — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.feature.resource — IMPORTS → nations (Runtime module namespace reference)
- resource_well.gui.feature.resource — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:36Z | runtime_introspection | Read-only REPL inventory: 135 symbols and 120 relationships.
