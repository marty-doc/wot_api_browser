# gui.shared.gui_items.processors.messages.items_processor_messages runtime API

- Module: gui.shared.gui_items.processors.messages.items_processor_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:41Z
- Symbols: 128
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.messages.items_processor_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BaseLayoutProcessorMessage", 
    "BattleAbilitiesApplyProcessorMessage", 
    "BattleBoostersApplyProcessorMessage", 
    "CURRENCY_TO_SM_TYPE", 
    "CURRENCY_TO_SM_TYPE_DISMANTLING", 
    "ConsumablesApplyProcessorMessage", 
    "EasyTankEquipApplyProcessorMessage", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_PRICE_ZERO", 
    "IWotPlusController", 
    "ItemBuyProcessorMessage", 
    "ItemDeconstructionProcessorMessage", 
    "ItemDestroyProcessorMessage", 
    "ItemInstallProcessorMessage", 
    "ItemRemoveProcessorMessage", 
    "LayoutApplyProcessorMessage", 
    "MultItemsDeconstructionProcessorMessage", 
    "OptDeviceRemoveProcessorMessage", 
    "OptDevicesApplyProcessorMessage", 
    "OptDevicesDemountProcessorMessage", 
    "R", 
    "SM_TYPE", 
    "ShellsApplyProcessorMessage", 
    "ZERO_MONEY", 
    "_ItemProcessorMessage", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPrice", 
    "logging", 
    "makeError", 
    "makeSuccess"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_formMessage", 
    "_getErrorMsgType", 
    "_getLayoutPrefix", 
    "_getMsgCtx", 
    "_getOperation", 
    "_getSuccessMsgType", 
    "makeErrorMsg", 
    "makeSuccessMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._formMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getErrorMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage.makeErrorMsg

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage.makeSuccessMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache"
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache"
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache"
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ItemBuyProcessorMessage__getPrice", 
    "_getMsgCtx", 
    "_getOperation", 
    "_getSuccessMsgType"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_count", 
    "_getMsgCtx", 
    "_getOpPrice", 
    "_getOperation", 
    "_getSuccessMsgType"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LayoutApplyProcessorMessage__getPrice", 
    "_LayoutApplyProcessorMessage__responsePrice", 
    "_getLayoutPrefix", 
    "_getMsgCtx", 
    "_getOperation", 
    "_getSuccessMsgType", 
    "_vehicle", 
    "makeSuccessMsg"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._LayoutApplyProcessorMessage__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage.makeSuccessMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MultItemsDeconstructionProcessorMessage__items", 
    "_getMsgCtx", 
    "_getOpPrice", 
    "_getOperation", 
    "getNames"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OptDeviceRemoveProcessorMessage__itemsCache", 
    "_OptDeviceRemoveProcessorMessage__wotPlusController", 
    "_getMsgCtx", 
    "_getSuccessMsgType", 
    "makeSuccessMsg"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage.makeSuccessMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLayoutPrefix", 
    "_getOperation"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage._getLayoutPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ITEMS_MSG_PREFIXES", 
    "_formMessage", 
    "_getErrorMsgType", 
    "_getMsgCtx", 
    "_getOperation", 
    "_getSuccessMsgType", 
    "_item", 
    "makeErrorMsg", 
    "makeSuccessMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._formMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getErrorMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage.makeErrorMsg

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage.makeSuccessMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages._logger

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

### gui.shared.gui_items.processors.messages.items_processor_messages.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "price", 
      "reverse", 
      "currency", 
      "useIcon", 
      "useStyle", 
      "ignoreZeros", 
      "justValue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "credits", 
      "False", 
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.messages.items_processor_messages.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 23, 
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

- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._formMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getErrorMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage.makeErrorMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BattleAbilitiesApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.BattleBoostersApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ConsumablesApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.EasyTankEquipApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.messages.items_processor_messages.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemDestroyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemInstallProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._LayoutApplyProcessorMessage__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage.getNames (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.MultItemsDeconstructionProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDeviceRemoveProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.ItemRemoveProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.OptDevicesDemountProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.BaseLayoutProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage._getLayoutPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages.ShellsApplyProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.LayoutApplyProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._formMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getErrorMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage.makeErrorMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage.makeSuccessMsg (Runtime class dictionary)
- gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.messages.items_processor_messages — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.messages.items_processor_messages — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.messages.items_processor_messages — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.messages.items_processor_messages — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:41Z | runtime_introspection | Read-only REPL inventory: 128 symbols and 127 relationships.
