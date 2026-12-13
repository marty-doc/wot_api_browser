# resource_well.gui.feature.processors runtime API

- Module: resource_well.gui.feature.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:36Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BigWorld", 
    "IResourceWellController", 
    "MessageConfirmator", 
    "NextSerialVehicleProcessor", 
    "Processor", 
    "PurchaseMode", 
    "PutResourcesProcessor", 
    "R", 
    "ResourceWellTakeBackProcessor", 
    "SM_TYPE", 
    "SyncValidator", 
    "SystemMessages", 
    "UNAVAILABLE_REWARD_ERROR", 
    "Waiting", 
    "_BasePutResourcesProcessor", 
    "_NextSerialVehicleConfirmator", 
    "_PutRewardValidator", 
    "_RESOURCE_WELL_MESSAGES", 
    "_ResourceLoadingConfirmator", 
    "absolute_import", 
    "adisp_async", 
    "backport", 
    "dependency", 
    "makeError", 
    "mergeResources", 
    "partial", 
    "plugins", 
    "processLoadingResources", 
    "showNextSerialVehiclesConfirm", 
    "showResourcesLoadingConfirm", 
    "splitResourcesByType", 
    "wg_async", 
    "wg_await"
  ]
}

### resource_well.gui.feature.processors.IResourceWellController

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

### resource_well.gui.feature.processors.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.IResourceWellController"
}

### resource_well.gui.feature.processors.MessageConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

### resource_well.gui.feature.processors.MessageConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.MessageConfirmator"
}

### resource_well.gui.feature.processors.NextSerialVehicleProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_NextSerialVehicleProcessor__resourceWell"
  ], 
  "bases": [
    "resource_well.gui.feature.processors._BasePutResourcesProcessor"
  ]
}

### resource_well.gui.feature.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Processor"
}

### resource_well.gui.feature.processors.PurchaseMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.feature.processors.PutResourcesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "resource_well.gui.feature.processors._BasePutResourcesProcessor"
  ]
}

### resource_well.gui.feature.processors.ResourceWellTakeBackProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResourceWellTakeBackProcessor__resourceWell", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### resource_well.gui.feature.processors.ResourceWellTakeBackProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.ResourceWellTakeBackProcessor"
}

### resource_well.gui.feature.processors.ResourceWellTakeBackProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.ResourceWellTakeBackProcessor"
}

### resource_well.gui.feature.processors.ResourceWellTakeBackProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.ResourceWellTakeBackProcessor"
}

### resource_well.gui.feature.processors.SyncValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

### resource_well.gui.feature.processors.SyncValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.SyncValidator"
}

### resource_well.gui.feature.processors.SyncValidator.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.SyncValidator"
}

### resource_well.gui.feature.processors.UNAVAILABLE_REWARD_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.processors.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.processors.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors.Waiting"
}

### resource_well.gui.feature.processors._BasePutResourcesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BasePutResourcesProcessor__resourceWell", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### resource_well.gui.feature.processors._BasePutResourcesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._BasePutResourcesProcessor"
}

### resource_well.gui.feature.processors._BasePutResourcesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._BasePutResourcesProcessor"
}

### resource_well.gui.feature.processors._BasePutResourcesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._BasePutResourcesProcessor"
}

### resource_well.gui.feature.processors._NextSerialVehicleConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_confirm", 
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### resource_well.gui.feature.processors._NextSerialVehicleConfirmator._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._NextSerialVehicleConfirmator"
}

### resource_well.gui.feature.processors._NextSerialVehicleConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._NextSerialVehicleConfirmator"
}

### resource_well.gui.feature.processors._PutRewardValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PutRewardValidator__resourceWell", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### resource_well.gui.feature.processors._PutRewardValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._PutRewardValidator"
}

### resource_well.gui.feature.processors._ResourceLoadingConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_confirm", 
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### resource_well.gui.feature.processors._ResourceLoadingConfirmator._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._ResourceLoadingConfirmator"
}

### resource_well.gui.feature.processors._ResourceLoadingConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.processors._ResourceLoadingConfirmator"
}

### resource_well.gui.feature.processors.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.mergeResources

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.partial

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

### resource_well.gui.feature.processors.processLoadingResources

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.showNextSerialVehiclesConfirm

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.showResourcesLoadingConfirm

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.splitResourcesByType

- Kind: function
- Signature: (resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.processors.wg_await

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

- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_METHOD → resource_well.gui.feature.processors.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.processors.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.feature.processors.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.feature.processors.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.feature.processors.MessageConfirmator — DECLARES_METHOD → resource_well.gui.feature.processors.MessageConfirmator._makeMeta (Runtime class dictionary)
- resource_well.gui.feature.processors.MessageConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- resource_well.gui.feature.processors.NextSerialVehicleProcessor — INHERITS → resource_well.gui.feature.processors._BasePutResourcesProcessor (Runtime class __bases__)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._Processor__confirm (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._Processor__validate (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._errorHandler (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._getResCodeHandler (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._request (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._response (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor._successHandler (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor.addPlugin (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor.addPlugins (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor.getPluginsByType (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — DECLARES_METHOD → resource_well.gui.feature.processors.Processor.request (Runtime class dictionary)
- resource_well.gui.feature.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.processors.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.processors.PutResourcesProcessor — INHERITS → resource_well.gui.feature.processors._BasePutResourcesProcessor (Runtime class __bases__)
- resource_well.gui.feature.processors.ResourceWellTakeBackProcessor — DECLARES_METHOD → resource_well.gui.feature.processors.ResourceWellTakeBackProcessor._errorHandler (Runtime class dictionary)
- resource_well.gui.feature.processors.ResourceWellTakeBackProcessor — DECLARES_METHOD → resource_well.gui.feature.processors.ResourceWellTakeBackProcessor._request (Runtime class dictionary)
- resource_well.gui.feature.processors.ResourceWellTakeBackProcessor — DECLARES_METHOD → resource_well.gui.feature.processors.ResourceWellTakeBackProcessor._successHandler (Runtime class dictionary)
- resource_well.gui.feature.processors.ResourceWellTakeBackProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- resource_well.gui.feature.processors.SyncValidator — DECLARES_METHOD → resource_well.gui.feature.processors.SyncValidator._validate (Runtime class dictionary)
- resource_well.gui.feature.processors.SyncValidator — DECLARES_METHOD → resource_well.gui.feature.processors.SyncValidator.validate (Runtime class dictionary)
- resource_well.gui.feature.processors.SyncValidator — INHERITS → gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting._Waiting__getWaiting (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.cancelCallback (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.close (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.getSuspendedWaiting (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.getWaiting (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.getWaitingView (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.hide (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.isOpened (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.isResumeLocked (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.isSuspended (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.isVisible (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.resume (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.rollback (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.show (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.snapshort (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — DECLARES_METHOD → resource_well.gui.feature.processors.Waiting.suspend (Runtime class dictionary)
- resource_well.gui.feature.processors.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.processors._BasePutResourcesProcessor — DECLARES_METHOD → resource_well.gui.feature.processors._BasePutResourcesProcessor._errorHandler (Runtime class dictionary)
- resource_well.gui.feature.processors._BasePutResourcesProcessor — DECLARES_METHOD → resource_well.gui.feature.processors._BasePutResourcesProcessor._request (Runtime class dictionary)
- resource_well.gui.feature.processors._BasePutResourcesProcessor — DECLARES_METHOD → resource_well.gui.feature.processors._BasePutResourcesProcessor._successHandler (Runtime class dictionary)
- resource_well.gui.feature.processors._BasePutResourcesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- resource_well.gui.feature.processors._NextSerialVehicleConfirmator — DECLARES_METHOD → resource_well.gui.feature.processors._NextSerialVehicleConfirmator._confirm (Runtime class dictionary)
- resource_well.gui.feature.processors._NextSerialVehicleConfirmator — DECLARES_METHOD → resource_well.gui.feature.processors._NextSerialVehicleConfirmator._gfMakeMeta (Runtime class dictionary)
- resource_well.gui.feature.processors._NextSerialVehicleConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- resource_well.gui.feature.processors._PutRewardValidator — DECLARES_METHOD → resource_well.gui.feature.processors._PutRewardValidator._validate (Runtime class dictionary)
- resource_well.gui.feature.processors._PutRewardValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- resource_well.gui.feature.processors._ResourceLoadingConfirmator — DECLARES_METHOD → resource_well.gui.feature.processors._ResourceLoadingConfirmator._confirm (Runtime class dictionary)
- resource_well.gui.feature.processors._ResourceLoadingConfirmator — DECLARES_METHOD → resource_well.gui.feature.processors._ResourceLoadingConfirmator._gfMakeMeta (Runtime class dictionary)
- resource_well.gui.feature.processors._ResourceLoadingConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- resource_well.gui.feature.processors.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- resource_well.gui.feature.processors — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- resource_well.gui.feature.processors — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- resource_well.gui.feature.processors — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- resource_well.gui.feature.processors — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:36Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 89 relationships.
