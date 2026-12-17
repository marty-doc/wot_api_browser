# gui.shared.tooltips.vehicle runtime API

- Module: gui.shared.tooltips.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:04Z
- Symbols: 918
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 129, 
  "attribute_names": [
    "AdditionalStatsBlockConstructor", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BaseVehicleAdvancedParametersTooltipData", 
    "BaseVehicleAdvancedParamsTooltipView", 
    "BaseVehicleParametersTooltipData", 
    "BaseVehicleParamsTooltipView", 
    "BlocksTooltipData", 
    "CURRENCY_SETTINGS", 
    "ClanLockAdditionalStatsBlockConstructor", 
    "CommonStatsBlockConstructor", 
    "CrewTypes", 
    "CrystalBlockConstructor", 
    "Currency", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DecoratedTooltipWindow", 
    "DefaultCrewMemberTooltipData", 
    "ExtendedVehicleInfoTooltipData", 
    "FreeXpReserveBlockConstructor", 
    "FrontlineRentBlockConstructor", 
    "GUI_ITEM_ECONOMY_CODE", 
    "HeaderBlockConstructor", 
    "ICON_TEXT_FRAMES", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestBonusController", 
    "ISettingsCore", 
    "ITEM_TYPES", 
    "ITradeInController", 
    "IWotPlusController", 
    "ItemPrice", 
    "LockAdditionalStatsBlockConstructor", 
    "MAX_STEERING_LOCK_ANGLE", 
    "MENU", 
    "NODE_STATE_FLAGS", 
    "NO_TANKMAN", 
    "ORDERED_ROLES", 
    "PARAM_STATE", 
    "PriceBlockConstructor", 
    "R", 
    "RELATIVE_PARAMS", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "RES_ICONS", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "RentLeftFormatter", 
    "RentalInfoProvider", 
    "RoamingLockAdditionalStatsBlockConstructor", 
    "RotationLockAdditionalStatsBlockConstructor", 
    "SHOT_DISPERSION_ANGLE", 
    "SimpleFormattedStatusBlockConstructor", 
    "SimplifiedBarVO", 
    "SimplifiedStatsBlockConstructor", 
    "StatusBlockConstructor", 
    "TOOLTIPS", 
    "TOOLTIP_TYPE", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TWIN_GUN_RELOAD_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "Tankman", 
    "TelecomBlockConstructor", 
    "ToolTipBaseData", 
    "UnlockProps", 
    "VEHICLE_CLASS_NAME", 
    "Vehicle", 
    "VehicleAdditionalItems", 
    "VehicleAdvancedParametersTooltipData", 
    "VehicleAdvancedParamsTooltipView", 
    "VehicleAnnouncementParametersTooltipData", 
    "VehicleAvgParameterTooltipData", 
    "VehicleAvgParamsTooltipView", 
    "VehicleInfoTooltipData", 
    "VehiclePreviewCrewMemberTooltipData", 
    "VehicleStatusTooltipData", 
    "VehicleTooltipBlockConstructor", 
    "VehicleTradeInPriceTooltipData", 
    "VehicleTradeInTooltipData", 
    "WHEELED_SPEED_MODE_SPEED", 
    "WHEELED_SWITCH_TIME", 
    "WotPlusBlockConstructor", 
    "WotPlusState", 
    "_ARTEFACT_TYPES", 
    "_BATTLE_BOOSTER", 
    "_CREW_TOOLTIP_PARAMS", 
    "_EQUIPMENT", 
    "_EXTRA_BONUS_TYPE", 
    "_HIDE_STATUS", 
    "_IS_SENIORITY", 
    "_OPTION_DEVICE", 
    "_PERK_BONUS_TYPE", 
    "_ROLE_BONUS_TYPE", 
    "_SHORTEN_TOOLTIP_CASES", 
    "_SKILL_BONUS_TYPE", 
    "_TOOLTIP_ANNOUNCEMENT_MAX_WIDTH", 
    "_TOOLTIP_MAX_WIDTH", 
    "_TOOLTIP_MIN_WIDTH", 
    "_getNeedValue", 
    "_logger", 
    "_makeModuleFitTooltipError", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "chain", 
    "constants", 
    "dependency", 
    "formatters", 
    "getBattlesLeft", 
    "getComplexStatus", 
    "getItemPricesVO", 
    "getItemRestorePricesVO", 
    "getItemSellPricesVO", 
    "getItemUnlockPricesVO", 
    "getMinRentItemPrice", 
    "getRoleUserName", 
    "getTimeLeftInfo", 
    "getTypeBigIconPath", 
    "getUnlockPrice", 
    "i18n", 
    "int2roman", 
    "isFreeXpReserveLimitReached", 
    "logging", 
    "makeCompoundPriceBlock", 
    "makeHtmlString", 
    "moneyWithIcon", 
    "param_formatter", 
    "params_helper", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeStatBlock", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor._makeStatBlock

- Kind: method
- Signature: (self, current, total, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "current", 
      "total", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BLOCKS_TOOLTIP_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ALIGN_CENTER", 
    "ALIGN_LEFT", 
    "ALIGN_RIGHT", 
    "LAYOUT_HORIZONTAL", 
    "LAYOUT_VERTICAL", 
    "TOOLTIP_ABILITY_BATTLE_RANK_BLOCK", 
    "TOOLTIP_ABILITY_BATTLE_RANK_ITEM_BLOCK", 
    "TOOLTIP_ACTION_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_CLIP_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_KEY_BLOCK_LINKAGE", 
    "TOOLTIP_ATLASICON_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_BADGE_INFO_BLOCK_LINKAGE", 
    "TOOLTIP_BATTLE_ROYALE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_BLUEPRINT_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_COMPLEX_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_ELITE_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LOCK_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_NORMAL_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WHITE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_BIG_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_SMALL_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_AWARD_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GOLD_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GRAY_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_BIG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LIGHT_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LINKAGE", 
    "TOOLTIP_COMPOUND_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_COUNTER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_CREW_SKILLS_BLOCK_LINKAGE", 
    "TOOLTIP_CUSTOMIZATION_ITEM_PROPERTY_BLOCK_LINKAGE", 
    "TOOLTIP_DASHLINE_ITEM_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_BATTLE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_GROUP_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGETEXT_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_NON_HISTORICAL_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_RARITY_HEADER_LINKAGE", 
    "TOOLTIP_IMAGE_TEXT_BLOCK_PROGRESSIVE_LINKAGE", 
    "TOOLTIP_ITEM_TITLE_DESC_BLOCK_LANKAGE", 
    "TOOLTIP_META_LEVEL_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_OPT_DEVICE_SLOT_BLOCK", 
    "TOOLTIP_QUEST_OR_CONDITION_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_REWARD_ITEM_BLOCK_LINKAGE", 
    "TOOLTIP_RANK_BLOCK_LINKAGE", 
    "TOOLTIP_RENDERER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_SALE_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_SESSION_STATS_EFFICIENCY_PARAM_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_EFFICIENCY_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_RESULTS_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_HEADER_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_STATUS_BLOCK", 
    "TOOLTIP_STATUS_DELTA_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BETWEEN_LINE_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_WITH_ICONS_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_WITH_BG_BLOCK_LINKAGE", 
    "TOOLTIP_TILE_LIST_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_DESC_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_VEHICLE_HEADER_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTooltipView"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData.getTooltipView

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BaseVehicleAdvancedParamsTooltipView__getTitleStr", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getAutoReloadTimeDescription", 
    "_getAutoReloadTimeExtendedDescription", 
    "_getShotDispersionAngleDescription", 
    "_hasExtendedInfo"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
  ]
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr

- Kind: method
- Signature: (self, titleParamName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "titleParamName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDisplayableData", 
    "getTooltipView", 
    "readyForAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.getDisplayableData

- Kind: method
- Signature: (self, paramName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.getTooltipView

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.readyForAdvanced

- Kind: method
- Signature: (*args, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_context", 
    "_extendedData", 
    "_fillModel", 
    "_formatValueText", 
    "_hasPerksBonuses", 
    "_onLoading", 
    "_paramName", 
    "_supportAdvanced", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._formatValueText

- Kind: method
- Signature: (style, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "style", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView"
}

### gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView"
}

### gui.shared.tooltips.vehicle.BlocksTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getContentMargin", 
    "_getHighLightType", 
    "_getWidth", 
    "_packBlocks", 
    "_setContentMargin", 
    "_setMargins", 
    "_setWidth", 
    "addAdvancedBlock", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._getContentMargin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._getHighLightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._getWidth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._setContentMargin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "top", 
      "left", 
      "bottom", 
      "right"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._setMargins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "afterBlock", 
      "afterSeparator"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "10", 
      "17"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData._setWidth

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData.addAdvancedBlock

- Kind: method
- Signature: (cls, data, disableAnim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "disableAnim"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.BlocksTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.CURRENCY_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BUY_BPCOIN_PRICE", 
    "BUY_CREDITS_PRICE", 
    "BUY_CRYSTAL_PRICE", 
    "BUY_EVENT_COIN_PRICE", 
    "BUY_GOLD_PRICE", 
    "DECONSTRUCT_EQUIPCOINS_PRICE", 
    "REMOVAL_CREDITS_PRICE", 
    "REMOVAL_CRYSTAL_PRICE", 
    "REMOVAL_EQUIPCOINS_PRICE", 
    "REMOVAL_GOLD_PRICE", 
    "RENT_CREDITS_PRICE", 
    "RENT_GOLD_PRICE", 
    "RESTORE_PRICE", 
    "SELL_PRICE", 
    "UNLOCK_PRICE", 
    "UPGRADABLE_CREDITS_PRICE", 
    "UPGRADABLE_EQUIPCOINS_PRICE", 
    "_CURRENCY_SETTINGS__BUY_SETTINGS", 
    "_CURRENCY_SETTINGS__DECONSTRUCT_SETTINGS", 
    "_CURRENCY_SETTINGS__REMOVAL_SETTINGS", 
    "_CURRENCY_SETTINGS__RENT_SETTINGS", 
    "_CURRENCY_SETTINGS__UPGRADABLE_SETTINGS", 
    "getBuySetting", 
    "getDeconstracutSetting", 
    "getRemovalSetting", 
    "getRentSetting", 
    "getUpgradableSetting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getBuySetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getDeconstracutSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getRemovalSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getRentSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getUpgradableSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeLockText"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor._makeLockText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CommonStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PARAMS", 
    "_CommonStatsBlockConstructor__CONDITIONAL_PARAMS", 
    "_CommonStatsBlockConstructor__OVERRIDED_PARAM_NAMES", 
    "_CommonStatsBlockConstructor__getHighlightedParams", 
    "_CommonStatsBlockConstructor__getShownParameters", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters

- Kind: method
- Signature: (self, paramsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CommonStatsBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.CrewTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.CrystalBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.CrystalBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.CrystalBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.shared.tooltips.vehicle.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.DUAL_ACCURACY_COOLING_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.DUAL_GUN_CHARGE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.DecoratedTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.shared.tooltips.vehicle.DecoratedTooltipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.DecoratedTooltipWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.DecoratedTooltipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.DecoratedTooltipWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_DefaultCrewMemberTooltipData__itemsCache", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData._packBlocks

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleInfoTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "errCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.HeaderBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.HeaderBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.HeaderBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ICON_TEXT_FRAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_XP_FACTOR", 
    "ALERT", 
    "ARROW_DOWN", 
    "ARROW_DOWN_DISABLED", 
    "ARROW_UP", 
    "ATTENTION", 
    "BONUS_BATTLE", 
    "BPBIT", 
    "BPCOIN", 
    "CLASS1", 
    "CLASS2", 
    "CLASS3", 
    "CLASS4", 
    "CREDITS", 
    "CREDITS_BIG", 
    "CRYSTAL", 
    "DEFRES", 
    "DOUBLE_XP_FACTOR", 
    "ELITE", 
    "ELITE_TANK_XP", 
    "ELITE_XP", 
    "EMPTY", 
    "EQUIP_COIN", 
    "EQUIP_COIN_BIG", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG", 
    "GOLD_DISCOUNT", 
    "LOCK", 
    "RANKED_POINTS", 
    "RENTALS", 
    "REWARD_SHEET", 
    "TANK_DAILYXPFACTOR", 
    "TANK_UNLOCK_PRICE", 
    "TRADE", 
    "VCOIN", 
    "WDR_COIN", 
    "XP", 
    "XP_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.IItemsCache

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

### gui.shared.tooltips.vehicle.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache"
}

### gui.shared.tooltips.vehicle.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache", 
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

### gui.shared.tooltips.vehicle.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache", 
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

### gui.shared.tooltips.vehicle.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache"
}

### gui.shared.tooltips.vehicle.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache", 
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

### gui.shared.tooltips.vehicle.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache", 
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

### gui.shared.tooltips.vehicle.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.IItemsCache"
}

### gui.shared.tooltips.vehicle.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext"
}

### gui.shared.tooltips.vehicle.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext"
}

### gui.shared.tooltips.vehicle.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.tooltips.vehicle.IRestBonusController.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController"
}

### gui.shared.tooltips.vehicle.IRestBonusController.getActualXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IRestBonusController.restBonusQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.IRestBonusController"
}

### gui.shared.tooltips.vehicle.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore"
}

### gui.shared.tooltips.vehicle.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore"
}

### gui.shared.tooltips.vehicle.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore"
}

### gui.shared.tooltips.vehicle.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore"
}

### gui.shared.tooltips.vehicle.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore"
}

### gui.shared.tooltips.vehicle.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 161, 
  "attribute_names": [
    "AMMOBAY_NAME", 
    "BATTLEABILITY_NAME", 
    "BATTLEBOOSTER_NAME", 
    "CHASSIS_DESC", 
    "CHASSIS_NAME", 
    "CHASSIS_TAGS", 
    "CREWSKINS_ITEMTYPE_COMMON", 
    "CREWSKINS_ITEMTYPE_EPIC", 
    "CREWSKINS_ITEMTYPE_RARE", 
    "CUSTOMIZATION_ATTACHMENT", 
    "CUSTOMIZATION_ATTACHMENT_RARITY", 
    "CUSTOMIZATION_CAMOUFLAGE", 
    "CUSTOMIZATION_DECAL", 
    "CUSTOMIZATION_EMBLEM", 
    "CUSTOMIZATION_ENUM", 
    "CUSTOMIZATION_INSCRIPTION", 
    "CUSTOMIZATION_MODIFICATION", 
    "CUSTOMIZATION_OUTFIT", 
    "CUSTOMIZATION_PAINT", 
    "CUSTOMIZATION_PERSONALNUMBER_1", 
    "CUSTOMIZATION_PERSONALNUMBER_2", 
    "CUSTOMIZATION_PERSONALNUMBER_3", 
    "CUSTOMIZATION_PLURAL_ATTACHMENT", 
    "CUSTOMIZATION_PLURAL_CAMOUFLAGE", 
    "CUSTOMIZATION_PLURAL_CUSTOMSTYLE", 
    "CUSTOMIZATION_PLURAL_DECAL", 
    "CUSTOMIZATION_PLURAL_EMBLEM", 
    "CUSTOMIZATION_PLURAL_ENUM", 
    "CUSTOMIZATION_PLURAL_INSCRIPTION", 
    "CUSTOMIZATION_PLURAL_MODIFICATION", 
    "CUSTOMIZATION_PLURAL_OUTFIT", 
    "CUSTOMIZATION_PLURAL_PAINT", 
    "CUSTOMIZATION_PLURAL_PERSONALNUMBER", 
    "CUSTOMIZATION_PLURAL_PROJECTIONDECAL", 
    "CUSTOMIZATION_PLURAL_STATTRACKER", 
    "CUSTOMIZATION_PLURAL_UNCUSTOMSTYLE", 
    "CUSTOMIZATION_PROJECTIONDECAL", 
    "CUSTOMIZATION_STATTRACKER", 
    "CUSTOMIZATION_STYLE", 
    "DUALGUN_NAME", 
    "ENGINE_DESC", 
    "ENGINE_NAME", 
    "ENGINE_TAGS", 
    "EQUIPMENT_DESC", 
    "EQUIPMENT_NAME", 
    "EQUIPMENT_TAGS", 
    "FUELTANK_NAME", 
    "FUEL_TANK_DESC", 
    "FUEL_TANK_NAME", 
    "FUEL_TANK_TAGS", 
    "GUN_DESC", 
    "GUN_NAME", 
    "GUN_TAGS", 
    "MARKER_IGR", 
    "OPTIONALDEVICE_DESC", 
    "OPTIONALDEVICE_NAME", 
    "OPTIONALDEVICE_TAGS", 
    "RADIO_DESC", 
    "RADIO_NAME", 
    "RADIO_TAGS", 
    "SHELL_DIMENSION_INCH", 
    "SHELL_DIMENSION_MM", 
    "SHELL_DIMENSION_SM", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_CR", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_HE", 
    "SHELL_KINDSABBREVIATION_ENUM", 
    "SHELL_KINDSABBREVIATION_HIGH_EXPLOSIVE", 
    "SHELL_KINDSABBREVIATION_HOLLOW_CHARGE", 
    "SHELL_KINDS_ARMOR_PIERCING", 
    "SHELL_KINDS_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_HOLLOW_CHARGE", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_UPPERCASE_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_UPPERCASE_HOLLOW_CHARGE", 
    "SHELL_NAME", 
    "SHOT_DESC", 
    "SHOT_NAME", 
    "SHOT_TAGS", 
    "SURVEYINGDEVICE_NAME", 
    "TANKMAN_GENDER_MAN", 
    "TANKMAN_GENDER_WOMAN", 
    "TANKMAN_ROLES_COMMANDER", 
    "TANKMAN_ROLES_DRIVER", 
    "TANKMAN_ROLES_ENUM", 
    "TANKMAN_ROLES_FEMALE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_RADIOMAN", 
    "TANKMAN_ROLES_GUNNER", 
    "TANKMAN_ROLES_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_RADIOMAN", 
    "TANKMAN_SKILLS_ENUM", 
    "TANKMAN_SKILLS_MAIN", 
    "TANKMAN_SKILLS_TYPE_ENUM", 
    "TANKMAN_SKILLS_TYPE_PERK", 
    "TANKMAN_SKILLS_TYPE_PERK_COMMON", 
    "TANKMAN_SKILLS_TYPE_PERK_SHORT", 
    "TANKMAN_SKILLS_TYPE_SKILL", 
    "TANKMAN_SKILLS_TYPE_SKILL_SHORT", 
    "TANKMAN_SKILL_NOT_BE_USED", 
    "TRACK_NAME", 
    "TURRETROTATOR_NAME", 
    "TURRET_DESC", 
    "TURRET_NAME", 
    "TURRET_TAGS", 
    "TWINGUN_NAME", 
    "VEHICLE_DESC", 
    "VEHICLE_NAME", 
    "VEHICLE_TAGS_AT_SPG_DESC", 
    "VEHICLE_TAGS_AT_SPG_NAME", 
    "VEHICLE_TAGS_HEAVY_TANK_DESC", 
    "VEHICLE_TAGS_HEAVY_TANK_NAME", 
    "VEHICLE_TAGS_LIGHT_TANK_DESC", 
    "VEHICLE_TAGS_LIGHT_TANK_NAME", 
    "VEHICLE_TAGS_MEDIUM_TANK_DESC", 
    "VEHICLE_TAGS_MEDIUM_TANK_NAME", 
    "VEHICLE_TAGS_SPG_DESC", 
    "VEHICLE_TAGS_SPG_NAME", 
    "WHEEL_NAME", 
    "customization", 
    "customizationPlural", 
    "shell_kindsabbreviation", 
    "tankman_roles", 
    "tankman_skills", 
    "tankman_skills_type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.ITEM_TYPES.customization

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITEM_TYPES.customizationPlural

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITEM_TYPES.shell_kindsabbreviation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_roles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_skills

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_skills_type

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.tooltips.vehicle.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToSell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToBuy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.IWotPlusController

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

### gui.shared.tooltips.vehicle.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.IWotPlusController", 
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

### gui.shared.tooltips.vehicle.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice"
}

### gui.shared.tooltips.vehicle.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ItemPrice"
}

### gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeLockBlock", 
    "_makeLockHeader", 
    "_makeLockText", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MAX_STEERING_LOCK_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.shared.tooltips.vehicle.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.NODE_STATE_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.vehicle.PARAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.PriceBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.PriceBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.PriceBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RELOAD_TIME_SECS_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.shared.tooltips.vehicle.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ROCKET_ACCELERATION_SPEED_LIMITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.RentLeftFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getRentBattlesLeftStr", 
    "getRentLeftStr", 
    "getRentRankedSeasonLeftStr", 
    "getRentSeasonLeftStr", 
    "getRentTimeLeftStr", 
    "getRentWinsLeftStr", 
    "getUntilTimeLeftStr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getRentBattlesLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "localization", 
      "formatter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getRentLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "localization", 
      "timeStyle", 
      "ctx", 
      "formatter", 
      "strForSpecialTimeFormat"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getRentRankedSeasonLeftStr

- Kind: method
- Signature: (self, rentData, timeStyle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentData", 
      "timeStyle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getRentSeasonLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "rentData", 
      "localization", 
      "formatter", 
      "timeStyle", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getRentTimeLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "localization", 
      "timeStyle", 
      "ctx", 
      "formatter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getRentWinsLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "localization", 
      "formatter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentLeftFormatter.getUntilTimeLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentLeftFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "finishTime", 
      "localization"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getLastFutureCycleRentInfo", 
    "_getSeasonExpiryTime", 
    "canRentRenewForSeason", 
    "getActiveSeasonRent", 
    "getExpiryState", 
    "getLastCycleRentInfo", 
    "getRentalPeriodInCycles", 
    "getTimeLeft", 
    "seasonsController"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.RentalInfoProvider"
  ]
}

### gui.shared.tooltips.vehicle.RentalInfoProvider._getLastFutureCycleRentInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider._getSeasonExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider.canRentRenewForSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider.getActiveSeasonRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider.getExpiryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider.getLastCycleRentInfo

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider.getRentalPeriodInCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RentalInfoProvider.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RentalInfoProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeLockText"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor._makeLockText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeLockHeader", 
    "_makeLockText"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor._makeLockHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor._makeLockText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.SHOT_DISPERSION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getHeaderFormatter"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.StatusBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor._getHeaderFormatter

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.SimplifiedBarVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.StatusBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StatusBlockConstructor__getTechTreeVehicleStatus", 
    "_StatusBlockConstructor__getVehicleStatus", 
    "_StatusBlockConstructor__lobbyContext", 
    "_getHeaderFormatter", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus

- Kind: method
- Signature: (self, config, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus

- Kind: method
- Signature: (self, showCustomStates, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showCustomStates", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.StatusBlockConstructor._getHeaderFormatter

- Kind: method
- Signature: (cls, statusLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statusLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.StatusBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4802, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.shared.tooltips.vehicle.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "part"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.TOOLTIP_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_ATTR", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_SELECTOR_INFO", 
    "BATTLE_ROYALE_WIDGET_INFO", 
    "BLUEPRINTS", 
    "BOOSTER", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CONTROL", 
    "CREW_BOOK", 
    "CREW_BUNDLE", 
    "CREW_SKIN", 
    "CYBER_SPORT", 
    "DEMOUNT_KIT", 
    "EFFICIENCY", 
    "EPIC_BATTLE_GIFT_TOKEN", 
    "EPIC_QUESTS", 
    "EPIC_RANK_UNLOCK", 
    "EPIC_SKILL_INFO", 
    "EQUIPMENT", 
    "FAKE", 
    "FORTIFICATIONS", 
    "FRONTLINE", 
    "HANGAR_TUTORIAL", 
    "IGR", 
    "MAP", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_SELECTOR_INFO", 
    "MARATHON", 
    "MODULE", 
    "NOT_RECRUITED_TANKMAN", 
    "PRIVATE_QUESTS", 
    "QUESTS", 
    "RANKED_CALENDAR_DAY", 
    "RANKED_CALENDAR_DAY_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_RANK", 
    "RANKED_SELECTABLE_REWARD", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_STEP", 
    "RANKED_YEAR_REWARD", 
    "REFERRAL_PROGRAMM", 
    "RESERVE", 
    "SESSION_STATS", 
    "SHELL", 
    "SKILL", 
    "SPECIAL_TANKMAN", 
    "TANKMAN", 
    "TECH_CUSTOMIZATION", 
    "TRADE_IN_INFO", 
    "TRADE_IN_INFO_NOT_AVAILABLE", 
    "TRADE_IN_STATE_NOT_AVAILABLE", 
    "VEHICLE", 
    "VEHICLE_COLLECTOR", 
    "VEHICLE_ELITE_BONUS", 
    "VEHICLE_FILTER", 
    "VEHICLE_HISTORICAL_REFERENCE", 
    "VEH_CMP_CUSTOMIZATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.vehicle.TURBOSHAFT_SPEED_MODE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.TWIN_GUN_RELOAD_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 128, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.tooltips.vehicle.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Tankman"
}

### gui.shared.tooltips.vehicle.TelecomBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "construct", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.TelecomBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.TelecomBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ToolTipBaseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "app", 
    "buildToolTip", 
    "context", 
    "getDisplayableData", 
    "getType", 
    "isDynamic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.ToolTipBaseData.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

### gui.shared.tooltips.vehicle.ToolTipBaseData.buildToolTip

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/__init__.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.ToolTipBaseData.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

### gui.shared.tooltips.vehicle.ToolTipBaseData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/__init__.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.ToolTipBaseData.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.ToolTipBaseData.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/__init__.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.UnlockProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "makeTuple"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
  ]
}

### gui.shared.tooltips.vehicle.UnlockProps.makeTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.UnlockProps", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.vehicle.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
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

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.VehicleAdditionalItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NO_CREW", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.VehicleAdditionalItems.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdditionalItems", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTooltipView"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData.getTooltipView

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehicleAdvancedParamsTooltipView__getBonusIcon", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillActiveVehicleParamItem", 
    "_fillBonuses", 
    "_fillFootNotes", 
    "_fillModel", 
    "_getAutoReloadTimeDescription", 
    "_getAutoReloadTimeExtendedDescription", 
    "_getTooltipGroupingForBonus", 
    "_hasExtendedInfo"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bnsID", 
      "bnsType", 
      "vehPostProgressionBonusLevels", 
      "isVehSkillTree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem

- Kind: method
- Signature: (self, itemModel, bonusCreationParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemModel", 
      "bonusCreationParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillFootNotes

- Kind: method
- Signature: (self, model, hasSituational)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "hasSituational"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus

- Kind: method
- Signature: (self, bonusType, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._hasExtendedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTooltipView"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData.getTooltipView

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AVG_TO_RANGE_PARAMETER_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

### gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleInfoTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LEFT_PADDING", 
    "_RIGHT_PADDING", 
    "_VehicleInfoTooltipData__createStatusBlock", 
    "_VehicleInfoTooltipData__itemsCache", 
    "_VehicleInfoTooltipData__restBonusCtrl", 
    "_getCrewIconBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleInfoTooltipData._VehicleInfoTooltipData__createStatusBlock

- Kind: method
- Signature: (self, vehicle, items, statsConfig, paramsConfig, valueWidth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleInfoTooltipData", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "items", 
      "statsConfig", 
      "paramsConfig", 
      "valueWidth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleInfoTooltipData._getCrewIconBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleInfoTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleInfoTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleInfoTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData._packBlocks

- Kind: method
- Signature: (self, role, tankmanID, slotIdx, name, vehicleName, icon, description, skillsItems, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "role", 
      "tankmanID", 
      "slotIdx", 
      "name", 
      "vehicleName", 
      "icon", 
      "description", 
      "skillsItems"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.VehicleStatusTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleStatusTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleStatusTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "construct", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleTradeInPriceTooltipData__itemsCache", 
    "getDisplayableData", 
    "tradeIn"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData.getDisplayableData

- Kind: method
- Signature: (self, tradeInVehicleCD, tradeOffVehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tradeInVehicleCD", 
      "tradeOffVehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.VehicleTradeInTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDisplayableData", 
    "tradeIn"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.shared.tooltips.vehicle.VehicleTradeInTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleTradeInTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.WHEELED_SPEED_MODE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.WHEELED_SWITCH_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle.WotPlusBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_WotPlusBlockConstructor__itemsCache", 
    "_WotPlusBlockConstructor__restBonusCtrl", 
    "_WotPlusBlockConstructor__wotPlusController", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.vehicle.WotPlusBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.vehicle.WotPlusBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.WotPlusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.tooltips.vehicle._BATTLE_BOOSTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._EXTRA_BONUS_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._HIDE_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._IS_SENIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._OPTION_DEVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._PERK_BONUS_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._ROLE_BONUS_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._SKILL_BONUS_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.vehicle._TOOLTIP_ANNOUNCEMENT_MAX_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.vehicle._TOOLTIP_MAX_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.vehicle._TOOLTIP_MIN_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.vehicle._getNeedValue

- Kind: function
- Signature: (price, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle._logger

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

### gui.shared.tooltips.vehicle._makeModuleFitTooltipError

- Kind: function
- Signature: (reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.vehicle.getBattlesLeft

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getComplexStatus

- Kind: function
- Signature: (statusKey, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "statusKey"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/__init__.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getItemRestorePricesVO

- Kind: function
- Signature: (*prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getItemSellPricesVO

- Kind: function
- Signature: (sellCurrency, *sellPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sellCurrency"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getItemUnlockPricesVO

- Kind: function
- Signature: (*unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getMinRentItemPrice

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getRoleUserName

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/role_presenter_helper.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getTimeLeftInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "timeLeft", 
      "timeStyle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getTypeBigIconPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "isElite"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.getUnlockPrice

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

### gui.shared.tooltips.vehicle.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.isFreeXpReserveLimitReached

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

### gui.shared.tooltips.vehicle.makeCompoundPriceBlock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "currencySetting", 
      "itemPrice", 
      "blockWidth", 
      "forcedText"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "150", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.vehicle.moneyWithIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "money", 
      "currType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.vehicle.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor._makeStatBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BLOCKS_TOOLTIP_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData — INHERITS → gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView — INHERITS → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.readyForAdvanced (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._formatValueText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._onLoading (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView.vehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView.viewModel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getBuySetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getDeconstracutSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getRemovalSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getRentSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getUpgradableSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.CommonStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CrewTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CrystalBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.CrystalBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CrystalBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.Currency — DECLARES_METHOD → gui.shared.tooltips.vehicle.Currency.convertExternal (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Currency — DECLARES_METHOD → gui.shared.tooltips.vehicle.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Currency — DECLARES_METHOD → gui.shared.tooltips.vehicle.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.DecoratedTooltipWindow — DECLARES_METHOD → gui.shared.tooltips.vehicle.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.shared.tooltips.vehicle.DecoratedTooltipWindow — DECLARES_METHOD → gui.shared.tooltips.vehicle.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.shared.tooltips.vehicle.DecoratedTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData — INHERITS → gui.shared.tooltips.vehicle.VehicleInfoTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.HeaderBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.HeaderBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.HeaderBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ICON_TEXT_FRAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.vehicle.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.vehicle.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.vehicle.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.vehicle.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ILobbyContext — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IRestBonusController — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IRestBonusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.vehicle.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ITEM_TYPES — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITEM_TYPES.customization (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getConfig (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — DECLARES_METHOD → gui.shared.tooltips.vehicle.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — DECLARES_METHOD → gui.shared.tooltips.vehicle.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_METHOD → gui.shared.tooltips.vehicle.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_METHOD → gui.shared.tooltips.vehicle.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_METHOD → gui.shared.tooltips.vehicle.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_METHOD → gui.shared.tooltips.vehicle.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_METHOD → gui.shared.tooltips.vehicle.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ItemPrice — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ItemPrice.price (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockHeader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.classesShort (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.contextmenu (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.datetime_months (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.denunciation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.header_level (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.levels (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.levels_roman (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.nations (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.tank_params (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — DECLARES_METHOD → gui.shared.tooltips.vehicle.MENU.tankmen (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.NODE_STATE_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.PARAM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.PriceBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.PriceBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.PriceBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getRentBattlesLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getRentLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getRentRankedSeasonLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getRentSeasonLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getRentTimeLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getRentWinsLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentLeftFormatter.getUntilTimeLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — DECLARES_METHOD → gui.shared.tooltips.vehicle.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider — INHERITS → gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor._makeLockHeader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.StatusBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.SimplifiedBarVO — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.StatusBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.StatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.StatusBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.vehicle.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.TOOLTIP_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman._compare (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getKpi (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.roles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_METHOD → gui.shared.tooltips.vehicle.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.descriptor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.icon (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.iconRank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.invID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isFemale (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isInTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.nationID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.role (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skin (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.skinID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.tooltips.vehicle.TelecomBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.TelecomBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TelecomBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ToolTipBaseData — DECLARES_METHOD → gui.shared.tooltips.vehicle.ToolTipBaseData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData — DECLARES_METHOD → gui.shared.tooltips.vehicle.ToolTipBaseData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData — DECLARES_METHOD → gui.shared.tooltips.vehicle.ToolTipBaseData.getType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData — DECLARES_METHOD → gui.shared.tooltips.vehicle.ToolTipBaseData.isDynamic (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ToolTipBaseData.app (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ToolTipBaseData — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.ToolTipBaseData.context (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ToolTipBaseData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.UnlockProps — DECLARES_METHOD → gui.shared.tooltips.vehicle.UnlockProps.makeTuple (Runtime class dictionary)
- gui.shared.tooltips.vehicle.UnlockProps — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdditionalItems — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdditionalItems.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdditionalItems — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData — INHERITS → gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillBonuses (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillFootNotes (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView — INHERITS → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData — INHERITS → gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView — INHERITS → gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleInfoTooltipData._VehicleInfoTooltipData__createStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleInfoTooltipData._getCrewIconBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData — INHERITS → gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleStatusTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleStatusTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleStatusTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTradeInTooltipData — DECLARES_METHOD → gui.shared.tooltips.vehicle.VehicleTradeInTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleTradeInTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._buildCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._compare (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._getDescriptor (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._getShortInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._mayPurchase (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle._sortByType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.clearCustomState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.copyCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getAnchors (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getCustomState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getMechanics (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getRentPackage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getShopIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasLockMode (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.hasStyle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.initCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.installPostProgression (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isGroupReady (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.mayPurchase (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.mayRent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.mayRestore (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.setCustomState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_METHOD → gui.shared.tooltips.vehicle.Vehicle.setOutfits (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.battleAbilities (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.battleBoosters (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.bonuses (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.buyPrices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.canSell (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.canTradeIn (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.canTradeOff (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.chassis (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.clanLock (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.compactDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.consumables (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.crew (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.crewIndices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.discountPercentage (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.engine (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.fuelTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.fullDescription (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.groupIDs (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.gun (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasConsumables (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasCrew (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasShells (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.hasTurrets (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.health (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.icon (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.iconContour (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.iconSmall (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.iconUnique (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.invID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAlive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isBroken (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isCollectible (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isCrewFull (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isDisabled (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isElite (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isEvent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isExternalRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isFavorite (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isFullyElite (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isInBattle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isInUnit (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isModeHidden (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isObserver (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isPremium (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isPurchased (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isRentable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isRented (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isScout (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isSecret (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isSelected (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isSpecial (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isTelecom (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isUnique (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isWotPlus (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.isXPToTman (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.lastCrew (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.level (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.lock (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.longUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.minRentDuration (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.minRentPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.miscAttrs (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.modelState (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.modules (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.name (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.optDevices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.outfits (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.postProgression (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.radio (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentCompensation (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentPackages (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.repairCost (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.restorePrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.role (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.roleActions (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.roleLabel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.searchableUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.settings (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.setupLayouts (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.shells (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.shortUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.tags (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.turret (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.type (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.typeDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.typeUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.unlockedBy (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.userName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — DECLARES_PROPERTY → gui.shared.tooltips.vehicle.Vehicle.xp (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.tooltips.vehicle.WotPlusBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.vehicle.WotPlusBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.WotPlusBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.WotPlusState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.vehicle.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.vehicle — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.tooltips.vehicle — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:04Z | runtime_introspection | Read-only REPL inventory: 918 symbols and 884 relationships.
