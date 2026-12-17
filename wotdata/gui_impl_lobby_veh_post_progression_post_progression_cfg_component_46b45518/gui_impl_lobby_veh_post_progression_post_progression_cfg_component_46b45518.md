# gui.impl.lobby.veh_post_progression.post_progression_cfg_component runtime API

- Module: gui.impl.lobby.veh_post_progression.post_progression_cfg_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:36Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CfgPairModificationTooltipView", 
    "CfgProgressionLevelTooltipView", 
    "EXT_MONEY_UNDEFINED", 
    "Event", 
    "ExtendedCurrency", 
    "ExtendedMoney", 
    "GROUP_ID_BY_FEATURE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IWalletController", 
    "ModificationModel", 
    "PostProgressionAvailability", 
    "PostProgressionBaseComponentView", 
    "PostProgressionCfgComponentView", 
    "PostProgressionCfgViewModel", 
    "PostProgressionCompletion", 
    "PostProgressionStepState", 
    "PriceItemModel", 
    "ProgressionAvailability", 
    "ProgressionState", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "R", 
    "RoleSlotTooltipView", 
    "SetupTooltipView", 
    "StepState", 
    "_AVAILABILITY_MAP", 
    "_COMPLETION_MAP", 
    "_STEP_STATE_MAP", 
    "_TOGGLING_COOLDOWN", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "factory", 
    "g_clientUpdateManager", 
    "iteritems", 
    "storeLastSeenStep", 
    "typing", 
    "vehicles"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "stepID", 
      "modificationId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/pair_modification_tooltip_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsUnlocked", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView._getIsUnlocked

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.EXT_MONEY_UNDEFINED

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.GUI_ITEM_TYPE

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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache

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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getPriceType", 
    "getRoleCategory", 
    "price", 
    "setRoleCategory"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getRoleCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.setRoleCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/modification_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_PostProgressionBaseComponentView__fillChildrenArray", 
    "_PostProgressionBaseComponentView__fillGridModel", 
    "_PostProgressionBaseComponentView__fillModificationsArray", 
    "_PostProgressionBaseComponentView__fillRestrictionsModel", 
    "_PostProgressionBaseComponentView__onMainStepSelectClick", 
    "_PostProgressionBaseComponentView__onMultiStepSelectClick", 
    "_PostProgressionBaseComponentView__onViewRendered", 
    "_PostProgressionBaseComponentView__updateSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_eventManager", 
    "_fillBonusesArray", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_initialize", 
    "_notifyCustomState", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_parseTooltipEvent", 
    "_removeListeners", 
    "_selectionProvider", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "_vehicle", 
    "onCustomProgressionState", 
    "onViewRendered", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray

- Kind: method
- Signature: (self, childrenArray, childrenIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "childrenArray", 
      "childrenIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel

- Kind: method
- Signature: (self, grid, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "grid", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray

- Kind: method
- Signature: (self, modsArray, modifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modsArray", 
      "modifications"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel

- Kind: method
- Signature: (self, restrictionsModel, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restrictionsModel", 
      "restrictions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillBonusesArray

- Kind: method
- Signature: (self, bonusesArray, kpiList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusesArray", 
      "kpiList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillControlsModel

- Kind: method
- Signature: (self, model, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillModification

- Kind: method
- Signature: (self, modModel, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modModel", 
      "modification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillMultiStepModel

- Kind: method
- Signature: (self, stepModel, step, selectedModID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stepModel", 
      "step", 
      "selectedModID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillPersistentBonuses

- Kind: method
- Signature: (self, bonuses, postProgression, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonuses", 
      "postProgression", 
      "completion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillSingleStepModel

- Kind: method
- Signature: (self, stepModel, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepModel", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._notifyCustomState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMainStepActionClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMultiStepActionClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._parseTooltipEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateAll

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateVehicle

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateViewModel

- Kind: method
- Signature: (self, viewModel, availabilityReason, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "availabilityReason", 
      "completion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_PostProgressionCfgComponentView__balance", 
    "_PostProgressionCfgComponentView__cancelLockToggling", 
    "_PostProgressionCfgComponentView__creditsRate", 
    "_PostProgressionCfgComponentView__fillPriceModel", 
    "_PostProgressionCfgComponentView__getStepsToPurchase", 
    "_PostProgressionCfgComponentView__getUnlockedMainSteps", 
    "_PostProgressionCfgComponentView__intCD", 
    "_PostProgressionCfgComponentView__itemsCache", 
    "_PostProgressionCfgComponentView__lockToggling", 
    "_PostProgressionCfgComponentView__lockTogglingCallbackID", 
    "_PostProgressionCfgComponentView__onGoBackAction", 
    "_PostProgressionCfgComponentView__onPurchaseClick", 
    "_PostProgressionCfgComponentView__onResearchAction", 
    "_PostProgressionCfgComponentView__onSyncCompleted", 
    "_PostProgressionCfgComponentView__togglingSteps", 
    "_PostProgressionCfgComponentView__unlockToggling", 
    "_PostProgressionCfgComponentView__updateLastSeenModification", 
    "_PostProgressionCfgComponentView__updateMoney", 
    "_PostProgressionCfgComponentView__updateTogglingLock", 
    "_PostProgressionCfgComponentView__walletController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_onPrebattleSwitchToggleClick", 
    "_removeListeners", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "createToolTipContent", 
    "invalidateVehicle", 
    "onGoBackAction", 
    "onResearchAction", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__cancelLockToggling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__fillPriceModel

- Kind: method
- Signature: (self, priceModel, price, checkResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "priceModel", 
      "price", 
      "checkResult"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getStepsToPurchase

- Kind: method
- Signature: (self, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getUnlockedMainSteps

- Kind: method
- Signature: (self, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__lockToggling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onGoBackAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onPurchaseClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onResearchAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__unlockToggling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateLastSeenModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateMoney

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateTogglingLock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillControlsModel

- Kind: method
- Signature: (self, model, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "postProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillModification

- Kind: method
- Signature: (self, modModel, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modModel", 
      "modification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillMultiStepModel

- Kind: method
- Signature: (self, stepModel, step, selectedModID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stepModel", 
      "step", 
      "selectedModID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillPersistentBonuses

- Kind: method
- Signature: (self, bonuses, postProgression, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonuses", 
      "postProgression", 
      "completion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillSingleStepModel

- Kind: method
- Signature: (self, stepModel, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepModel", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMainStepActionClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMultiStepActionClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onPrebattleSwitchToggleClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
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

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateAll

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateVehicle

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateViewModel

- Kind: method
- Signature: (self, viewModel, availabilityReason, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "availabilityReason", 
      "completion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.invalidateVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getPurchasePreviewType", 
    "onGoBackAction", 
    "onResearchAction", 
    "purchasePreview"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_cfg_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.getPurchasePreviewType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_cfg_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.purchasePreview

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LOCKED", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsEnough", 
    "getName", 
    "getValue", 
    "setIsEnough", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getIsEnough

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setIsEnough

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/price_item_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "UNAVAILABLEBATTLE", 
    "UNAVAILABLEBREAKER", 
    "UNAVAILABLEBROKEN", 
    "UNAVAILABLEELITE", 
    "UNAVAILABLEFORMATION", 
    "UNAVAILABLEPURCHASE", 
    "UNAVAILABLERENT", 
    "UNAVAILABLERENTOVER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FINAL", 
    "INITIAL", 
    "TRANSITIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseCheckResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.isEnoughMoney

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsume

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsumeWithExhange

- Kind: method
- Signature: (cls, balance, price, creditsRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "balance", 
      "price", 
      "creditsRate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RoleSlotTooltipView__fillRole", 
    "_RoleSlotTooltipView__fillRolesData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRole

- Kind: method
- Signature: (self, roleModel, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roleModel", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._onLoading

- Kind: method
- Signature: (self, step, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/role_slot_tooltip_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView._onLoading

- Kind: method
- Signature: (self, step, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/setup_tooltip_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component._TOGGLING_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.storeLastSeenStep

- Kind: function
- Signature: (vehicleIntCD, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleIntCD", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 66, 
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

- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedCurrency — INHERITS → gui.shared.money.Currency (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.xp (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.setRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._notifyCustomState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__cancelLockToggling (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getStepsToPurchase (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getUnlockedMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__lockToggling (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onGoBackAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onPurchaseClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onResearchAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__unlockToggling (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateLastSeenModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateMoney (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateTogglingLock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onPrebattleSwitchToggleClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.invalidateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView — INHERITS → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.getPurchasePreviewType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.purchasePreview (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getIsEnough (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setIsEnough (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseCheckResult — INHERITS → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:36Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 135 relationships.
