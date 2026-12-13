# gui.shared.gui_items.processors.veh_post_progression runtime API

- Module: gui.shared.gui_items.processors.veh_post_progression
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:17Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.veh_post_progression

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChangeVehicleSetupEquipments", 
    "DiscardPairsProcessor", 
    "EXT_MONEY_ZERO", 
    "FEATURE_BY_GROUP_ID", 
    "PostProgressionProcessor", 
    "Processor", 
    "PurchasePairProcessor", 
    "PurchaseStepsProcessor", 
    "PurchaseVehSkillTreeStepsProcessor", 
    "R", 
    "SM_TYPE", 
    "SetEquipmentSlotTypeProcessor", 
    "Sounds", 
    "SwitchPrebattleAmmoPanelAvailability", 
    "absolute_import", 
    "backport", 
    "getFullXPFromXPPrice", 
    "makeBuyPairMsg", 
    "makeChangeSlotCategoryMsg", 
    "makeDiscardPairsMsg", 
    "makeModificationErrorMsg", 
    "makePurchasePerksMsg", 
    "makePurchaseStepsMsg", 
    "makeSetSlotCategoryMsg", 
    "makeSuccess", 
    "playSound", 
    "plugins", 
    "pushMessage", 
    "showResearchConfirmDialog", 
    "text_styles", 
    "typing"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChangeVehicleSetupEquipments__groupID", 
    "_ChangeVehicleSetupEquipments__layoutIdx", 
    "_request", 
    "_skipRentalIsOver"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments"
}

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._skipRentalIsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments"
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DiscardPairsProcessor__modIDs", 
    "_DiscardPairsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.EXT_MONEY_ZERO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IS_GAMEFACE_SUPPORTED", 
    "_PostProgressionProcessor__setupPlugins", 
    "_getVehicle", 
    "_skipRentalIsOver", 
    "_vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._PostProgressionProcessor__setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._skipRentalIsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor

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

### gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PurchasePairProcessor__discardMod", 
    "_PurchasePairProcessor__modID", 
    "_PurchasePairProcessor__stepID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PurchaseStepsProcessor__getPrice", 
    "_PurchaseStepsProcessor__price", 
    "_PurchaseStepsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PurchaseVehSkillTreeStepsProcessor__getPrice", 
    "_PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText", 
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SetEquipmentSlotTypeProcessor__isChange", 
    "_SetEquipmentSlotTypeProcessor__slotID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor"
}

### gui.shared.gui_items.processors.veh_post_progression.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SwitchPrebattleAmmoPanelAvailability__enabled", 
    "_SwitchPrebattleAmmoPanelAvailability__groupID", 
    "_SwitchPrebattleAmmoPanelAvailability__vehName", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability"
}

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability"
}

### gui.shared.gui_items.processors.veh_post_progression.getFullXPFromXPPrice

- Kind: function
- Signature: (balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makeBuyPairMsg

- Kind: function
- Signature: (vehicle, stepID, modID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makeChangeSlotCategoryMsg

- Kind: function
- Signature: (vehicle, slot, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makeDiscardPairsMsg

- Kind: function
- Signature: (vehicle, modifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makeModificationErrorMsg

- Kind: function
- Signature: (msgKey=ResAccessor(resId=111268, path=R.strings.system_messages.vehiclePostProgression.)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makePurchasePerksMsg

- Kind: function
- Signature: (vehicle, stepIDs, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makePurchaseStepsMsg

- Kind: function
- Signature: (vehicle, stepIDs, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makeSetSlotCategoryMsg

- Kind: function
- Signature: (vehicle, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.veh_post_progression.showResearchConfirmDialog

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

- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.destroy (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._PostProgressionProcessor__setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._getVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:17Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 61 relationships.
