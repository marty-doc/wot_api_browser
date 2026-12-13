# comp7.gui.impl.lobby.meta_view.pages.progression_page runtime API

- Module: comp7.gui.impl.lobby.meta_view.pages.progression_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:52Z
- Symbols: 349
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.pages.progression_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BattlesIndicatorTooltip", 
    "COMP7_PROGRESSION_PAGE_C11N_PROGRESS", 
    "COMP7_UI_SECTION", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "CustomizationTasksModel", 
    "CustomizationTooltipContext", 
    "DailyVehicleData", 
    "DamageIndicatorTooltip", 
    "DayStatisticsModel", 
    "DayTooltip", 
    "Division", 
    "DivisionTooltip", 
    "FifthRankTooltip", 
    "GUI_ITEM_TYPE", 
    "GeneralRankTooltip", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IItemsCache", 
    "LastUpdateTooltip", 
    "MetaRootViews", 
    "PageState", 
    "PageSubModelPresenter", 
    "PrestigeIndicatorTooltip", 
    "Priority", 
    "ProgressCacherUI", 
    "ProgressionItemModel", 
    "ProgressionModel", 
    "ProgressionPage", 
    "ProgressionTableTooltip", 
    "R", 
    "REQ_CRITERIA", 
    "Rank", 
    "RankInactivityTooltip", 
    "RankIndicatorTooltip", 
    "SM_TYPE", 
    "SeasonName", 
    "SixthRankTooltip", 
    "StatisticsMode", 
    "TOOLTIPS_CONSTANTS", 
    "TopVehicleStatisticsModel", 
    "VehicleRolesTooltipView", 
    "WinsIndicatorTooltip", 
    "_c11nTaskSortKey", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "comp7_model_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "createTooltipData", 
    "decimal_round", 
    "dependency", 
    "division", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "first", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getComp7ProgressionStyle", 
    "getDescriptionAndProgressFromC11nDecalQuest", 
    "getMaxLevelAndBattlesVehicleSortKey", 
    "getVehicleForStyle", 
    "isC11nItemTokenAttainable", 
    "logging", 
    "meta_view_helper", 
    "partial", 
    "pushMessage", 
    "replaceNoneKwargsModel", 
    "round_py2_style_int", 
    "selectStyleAndDecalInC11nHangar", 
    "showComp7MetaRootTab", 
    "showComp7SeasonVehiclesStatisticsView", 
    "text", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattlesIndicatorTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.COMP7_PROGRESSION_PAGE_C11N_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.COMP7_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getCustomizationId", 
    "getDelta", 
    "getDescription", 
    "getIconKey", 
    "getMaxProgress", 
    "getProgressionLevel", 
    "setCurrentProgress", 
    "setCustomizationId", 
    "setDelta", 
    "setDescription", 
    "setIconKey", 
    "setMaxProgress", 
    "setProgressionLevel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getCustomizationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getMaxProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setCustomizationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setDelta

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setMaxProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DailyVehicleData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "avgDamage", 
    "avgDamageAssisted", 
    "avgPrestigePoints", 
    "battleCountDrawPerUnitType", 
    "battleCountLossPerUnitType", 
    "battleCountWinPerUnitType", 
    "battleLengthTotalSecondsPerUnitType", 
    "damageEfficiency", 
    "damageReceivedPerUnitType", 
    "dayIndex", 
    "firstBattleTimestampsPerUnitType", 
    "fragsEfficiency", 
    "fragsPerUnitType", 
    "lastBattleTimestampsPerUnitType", 
    "prestigePoints", 
    "totalAssistedPerUnitType", 
    "totalBattles", 
    "totalDamagePerUnitType", 
    "totalDeathsPerUnitType", 
    "totalPlatoonBattles", 
    "totalSoloBattles", 
    "totalSuperPlatoonBattles", 
    "vehicleCD", 
    "winsEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DamageIndicatorTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDiff", 
    "getDivision", 
    "getHasBattles", 
    "getIsQualification", 
    "getRankInactivityPenalty", 
    "getRatingPoints", 
    "setDiff", 
    "setDivision", 
    "setHasBattles", 
    "setIsQualification", 
    "setRankInactivityPenalty", 
    "setRatingPoints"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.pages.statistics_model.StatisticsModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getHasBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getIsQualification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getRankInactivityPenalty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getRatingPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setDivision

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setHasBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setIsQualification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setRankInactivityPenalty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setRatingPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DayTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "D", 
    "E", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DivisionTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_GeneralRankTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache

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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_LastUpdateTooltip__comp7Controller", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.PageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "INITIAL", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.PageSubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.PageSubModelPresenter.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.PageSubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PrestigeIndicatorTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.Priority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.Priority.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.Priority"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getDelta", 
    "reset", 
    "setProgress", 
    "setUiFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.getDelta

- Kind: method
- Signature: (self, key, newProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.reset

- Kind: method
- Signature: (self, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.setProgress

- Kind: method
- Signature: (self, key, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.setUiFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getHasRankInactivity", 
    "setHasRankInactivity"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel.getHasRankInactivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel.setHasRankInactivity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "DEFAULT_SELECTED_DAY", 
    "_initialize", 
    "getCurrentDayIndex", 
    "getCurrentScore", 
    "getCustomizationTasks", 
    "getCustomizationTasksType", 
    "getIsLastBestUserPointsValueLoading", 
    "getIsStatisticsLoading", 
    "getItems", 
    "getItemsType", 
    "getLastBestUserPointsValue", 
    "getLeaderboardUpdateTimestamp", 
    "getPageState", 
    "getQualificationModelType", 
    "getRankInactivityCount", 
    "getSeasonStatisticsModelType", 
    "getSelectedDayIndex", 
    "getStatisticsByDay", 
    "getStatisticsByDayType", 
    "getStatisticsMode", 
    "getStatisticsUpdateTimestamp", 
    "getTopVehiclesStatistics", 
    "getTopVehiclesStatisticsType", 
    "onCustomizationProgressShown", 
    "onOpenCustomization", 
    "onOpenVehicleStats", 
    "onRefresh", 
    "onSelectDay", 
    "qualificationModel", 
    "seasonStatisticsModel", 
    "setCurrentDayIndex", 
    "setCurrentScore", 
    "setCustomizationTasks", 
    "setIsLastBestUserPointsValueLoading", 
    "setIsStatisticsLoading", 
    "setItems", 
    "setLastBestUserPointsValue", 
    "setLeaderboardUpdateTimestamp", 
    "setPageState", 
    "setRankInactivityCount", 
    "setSelectedDayIndex", 
    "setStatisticsByDay", 
    "setStatisticsMode", 
    "setStatisticsUpdateTimestamp", 
    "setTopVehiclesStatistics"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCurrentDayIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCurrentScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCustomizationTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCustomizationTasksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getIsLastBestUserPointsValueLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getIsStatisticsLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getLastBestUserPointsValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getPageState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getQualificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getRankInactivityCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getSeasonStatisticsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getSelectedDayIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsByDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsByDayType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getTopVehiclesStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getTopVehiclesStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.qualificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.seasonStatisticsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setCurrentDayIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setCurrentScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setCustomizationTasks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setIsLastBestUserPointsValueLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setIsStatisticsLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setLastBestUserPointsValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setPageState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setRankInactivityCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setSelectedDayIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setStatisticsByDay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setStatisticsMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setStatisticsUpdateTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setTopVehiclesStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_ProgressionPage__c11n", 
    "_ProgressionPage__comp7Controller", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onClientUpdated", 
    "_ProgressionPage__onCustomizationProgressShown", 
    "_ProgressionPage__onOpenCustomization", 
    "_ProgressionPage__onOpenVehicleStats", 
    "_ProgressionPage__onProgressionDataUpdate", 
    "_ProgressionPage__onRankRewardsPageOpen", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectDay", 
    "_ProgressionPage__populateCustomizationTasksModels", 
    "_ProgressionPage__setCurrentScore", 
    "_ProgressionPage__setLeaderBoardAsyncData", 
    "_ProgressionPage__setRanksItems", 
    "_ProgressionPage__updateCustomizationTasks", 
    "_ProgressionPage__updateDailyStats", 
    "_ProgressionPage__updateDailyVehicleStats", 
    "_ProgressionPage__updateData", 
    "_ProgressionPage__updateProgressionData", 
    "_ProgressionPage__updateQualificationData", 
    "_ProgressionPage__updateSeasonStats", 
    "_ProgressionPage__updateSeasonVehicleStats", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onCustomizationProgressShown

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onOpenCustomization

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onOpenVehicleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onProgressionDataUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onRankRewardsPageOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onSelectDay

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__populateCustomizationTasksModels

- Kind: method
- Signature: (self, itemsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__setCurrentScore

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__setLeaderBoardAsyncData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__setRanksItems

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateCustomizationTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateDailyStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateDailyVehicleStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateProgressionData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateQualificationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateSeasonStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateSeasonVehicleStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ProgressionTableTooltip__comp7Controller", 
    "_ProgressionTableTooltip__setupRanksTable", 
    "_ProgressionTableTooltip__updateTooltipProgressionData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._ProgressionTableTooltip__setupRanksTable

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._ProgressionTableTooltip__updateTooltipProgressionData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankInactivityTooltip__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankIndicatorTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.StatisticsMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DAY", 
    "SEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TOOLTIPS_CONSTANTS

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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getAssist", 
    "getBattles", 
    "getDamage", 
    "getDestruction", 
    "getMaxFrags", 
    "getPrestigePoints", 
    "getWinSeries", 
    "setAssist", 
    "setBattles", 
    "setDamage", 
    "setDestruction", 
    "setMaxFrags", 
    "setPrestigePoints", 
    "setWinSeries"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getAssist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getDestruction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getPrestigePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getWinSeries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setAssist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setDamage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setDestruction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setMaxFrags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setPrestigePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setWinSeries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView._onLoading

- Kind: method
- Signature: (self, vehicleCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_WinsIndicatorTooltip__params", 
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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page._c11nTaskSortKey

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.g_currentVehicle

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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.getComp7ProgressionStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.getDescriptionAndProgressFromC11nDecalQuest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.getMaxLevelAndBattlesVehicleSortKey

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.getVehicleForStyle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.isC11nItemTokenAttainable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.partial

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

### comp7.gui.impl.lobby.meta_view.pages.progression_page.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.selectStyleAndDecalInC11nHangar

- Kind: function
- Signature: (c11n, items, styleCD, decalCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.showComp7MetaRootTab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.showComp7SeasonVehiclesStatisticsView

- Kind: function
- Signature: (closeCallback=, vehicleCD=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.pages.progression_page.text

- Kind: function
- Signature: (resId, *args, **kwargs)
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

- comp7.gui.impl.lobby.meta_view.pages.progression_page.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.BattlesIndicatorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getCustomizationId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getMaxProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.getProgressionLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setCustomizationId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setMaxProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel.setProgressionLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTasksModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext._make (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.context (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.level (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DailyVehicleData — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DamageIndicatorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getDiff (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getHasBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getIsQualification (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getRankInactivityPenalty (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.getRatingPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setDiff (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setHasBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setIsQualification (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setRankInactivityPenalty (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel.setRatingPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayStatisticsModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.meta_view.pages.statistics_model.StatisticsModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DayTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.DivisionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.Division — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.FifthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.GeneralRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.LastUpdateTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.PageState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.PageSubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.PageSubModelPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.PrestigeIndicatorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.Priority — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.Priority.convertFromNC (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.Priority — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.getDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.reset (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.setProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI.setUiFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressCacherUI — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionItemModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCurrentDayIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getCustomizationTasksType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getIsLastBestUserPointsValueLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getIsStatisticsLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getLastBestUserPointsValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getPageState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getSeasonStatisticsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getSelectedDayIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsByDay (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsByDayType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getStatisticsUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getTopVehiclesStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.getTopVehiclesStatisticsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setCurrentDayIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setIsLastBestUserPointsValueLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setIsStatisticsLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setLastBestUserPointsValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setPageState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setSelectedDayIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setStatisticsByDay (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setStatisticsMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setStatisticsUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.setTopVehiclesStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel.seasonStatisticsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onClientUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onCustomizationProgressShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onOpenCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onOpenVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onProgressionDataUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onRankRewardsPageOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__onSelectDay (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__populateCustomizationTasksModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__setLeaderBoardAsyncData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__setRanksItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateDailyStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateDailyVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateSeasonStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._ProgressionPage__updateSeasonVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._ProgressionTableTooltip__setupRanksTable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._ProgressionTableTooltip__updateTooltipProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.ProgressionTableTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.RankInactivityTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.RankIndicatorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.SixthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.StatisticsMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getAssist (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getDamage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getDestruction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getMaxFrags (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getPrestigePoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.getWinSeries (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setAssist (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setDamage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setDestruction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setMaxFrags (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setPrestigePoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel.setWinSeries (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.TopVehicleStatisticsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.VehicleRolesTooltipView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.WinsIndicatorTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → comp7.gui.impl.lobby.meta_view.meta_view_helper (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.progression_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:03Z | runtime_introspection | Read-only REPL inventory: 349 symbols and 335 relationships.
