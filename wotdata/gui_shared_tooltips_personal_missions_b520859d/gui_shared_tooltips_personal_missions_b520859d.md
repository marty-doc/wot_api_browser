# gui.shared.tooltips.personal_missions runtime API

- Module: gui.shared.tooltips.personal_missions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:36Z
- Symbols: 399
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.personal_missions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ALLIANCES_TAGS_ORDER", 
    "ALLIANCE_IDS", 
    "AWARDS_SIZES", 
    "AwardSheetPresenter", 
    "BADGES_ICONS", 
    "BADGES_STRIPS_ICONS", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BadgeTooltipData", 
    "BasicFreeSheetTooltip", 
    "BlocksTooltipData", 
    "CompletionTokensBonusFormatter", 
    "FreeSheetNotEnoughTooltip", 
    "FreeSheetReturnTooltip", 
    "FreeSheetTooltip", 
    "FreeSheetUsedTooltip", 
    "GUI_NATIONS", 
    "HANGAR_HEADER_QUESTS", 
    "HANGAR_HEADER_QUESTS_TO_PM_BRANCH", 
    "ICON_TEXT_FRAMES", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LoyalServiceTooltipData", 
    "NATIONS", 
    "OperationPostponedTooltipData", 
    "OperationState", 
    "OperationTooltipData", 
    "OperationsChainDetailsTooltipData", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PMTooltipConditionsFormatters", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PersonalMissionInfoTooltipData", 
    "PersonalMissionPreviewTooltipData", 
    "PersonalMissionsMapRegionTooltipData", 
    "R", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "TOOLTIP_TYPE", 
    "TankModuleTooltipData", 
    "TankwomanTooltipData", 
    "TooltipOperationAwardComposer", 
    "TooltipPostponedOperationAwardComposer", 
    "UniqueCamouflageTooltip", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "doesTextExist", 
    "findFirst", 
    "first", 
    "formatCompleteCount", 
    "formatters", 
    "g_currentVehicle", 
    "getNationsFilterAssetPath", 
    "getNationsForChain", 
    "getOperationStatus", 
    "getPMInstalledVehDetails", 
    "getPersonalMissionsOperationTooltipsPacker", 
    "getPlayerName", 
    "icons", 
    "isOperationAvailableByVehicles", 
    "iteritems", 
    "itervalues", 
    "missions_helper", 
    "text_styles", 
    "typing", 
    "wasOperationActivatedBefore"
  ]
}

### gui.shared.tooltips.personal_missions.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.personal_missions.AwardSheetPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Size", 
    "_AwardSheetPresenter__navigation", 
    "getIcon", 
    "getPawnedIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.personal_missions.AwardSheetPresenter.getIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.AwardSheetPresenter"
}

### gui.shared.tooltips.personal_missions.AwardSheetPresenter.getPawnedIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.AwardSheetPresenter"
}

### gui.shared.tooltips.personal_missions.BADGES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.personal_missions.BADGES_STRIPS_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "X100", 
    "X64", 
    "X68"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.personal_missions.BLOCKS_TOOLTIP_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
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

### gui.shared.tooltips.personal_missions.BadgeTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BadgeTooltipData__getImageBlock", 
    "_BadgeTooltipData__itemsCache", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.BadgeTooltipData._BadgeTooltipData__getImageBlock

- Kind: method
- Signature: (badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BadgeTooltipData"
}

### gui.shared.tooltips.personal_missions.BadgeTooltipData._packBlocks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BadgeTooltipData"
}

### gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDescriptionBlock", 
    "_getInfoBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._getDescriptionBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
}

### gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._getInfoBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
}

### gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.shared.tooltips.personal_missions.BlocksTooltipData._getContentMargin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData._getHighLightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData._getWidth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData._setContentMargin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData._setMargins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData._setWidth

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData.addAdvancedBlock

- Kind: method
- Signature: (cls, data, disableAnim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.BlocksTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.BlocksTooltipData"
}

### gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getTooltip", 
    "_getUniqueName", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter"
}

### gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getImages

- Kind: method
- Signature: (cls, imageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter"
}

### gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getTooltip

- Kind: method
- Signature: (cls, tooltipID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter"
}

### gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getUniqueName

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter"
}

### gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getUserName

- Kind: method
- Signature: (cls, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter"
}

### gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFooterBlock", 
    "_getInfoBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
  ]
}

### gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getFooterBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip"
}

### gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getInfoBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip"
}

### gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInfoBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
  ]
}

### gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip._getInfoBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip"
}

### gui.shared.tooltips.personal_missions.FreeSheetTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescriptionBlock", 
    "_getFooterBlock", 
    "_getMainBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
  ]
}

### gui.shared.tooltips.personal_missions.FreeSheetTooltip._getDescriptionBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
}

### gui.shared.tooltips.personal_missions.FreeSheetTooltip._getFooterBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
}

### gui.shared.tooltips.personal_missions.FreeSheetTooltip._getMainBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
}

### gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescriptionBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
  ]
}

### gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip._getDescriptionBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip"
}

### gui.shared.tooltips.personal_missions.HANGAR_HEADER_QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.personal_missions.ICON_TEXT_FRAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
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

### gui.shared.tooltips.personal_missions.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.personal_missions.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache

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

### gui.shared.tooltips.personal_missions.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IItemsCache"
}

### gui.shared.tooltips.personal_missions.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.shared.tooltips.personal_missions.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

### gui.shared.tooltips.personal_missions.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### gui.shared.tooltips.personal_missions.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

### gui.shared.tooltips.personal_missions.LoyalServiceTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescription"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.BadgeTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.LoyalServiceTooltipData._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.LoyalServiceTooltipData"
}

### gui.shared.tooltips.personal_missions.NATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ALL_ENUM", 
    "ALL_GENETIVECASE_ENUM", 
    "CHINA", 
    "CHINA_GENETIVECASE", 
    "CZECH", 
    "CZECH_GENETIVECASE", 
    "FRANCE", 
    "FRANCE_GENETIVECASE", 
    "GERMANY", 
    "GERMANY_GENETIVECASE", 
    "ITALY", 
    "ITALY_GENETIVECASE", 
    "JAPAN", 
    "JAPAN_GENETIVECASE", 
    "POLAND", 
    "POLAND_GENETIVECASE", 
    "SWEDEN", 
    "SWEDEN_GENETIVECASE", 
    "UK", 
    "UK_GENETIVECASE", 
    "USA", 
    "USA_GENETIVECASE", 
    "USSR", 
    "USSR_GENETIVECASE", 
    "all", 
    "genetiveCase"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.personal_missions.NATIONS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.NATIONS"
}

### gui.shared.tooltips.personal_missions.NATIONS.genetiveCase

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.NATIONS"
}

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAwardsBlock", 
    "_getMissionsBlock", 
    "_getStatusBlock", 
    "_getTooltipFormatter", 
    "_lobbyCtx"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.OperationTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getAwardsBlock

- Kind: method
- Signature: (cls, bonuses, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getMissionsBlock

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getStatusBlock

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getTooltipFormatter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "LOCKED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.tooltips.personal_missions.OperationTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "PROGRESS_COUNT_TEMPLATE", 
    "_OperationTooltipData__eventsCache", 
    "_OperationTooltipData__settingsCore", 
    "_getAwardsBlock", 
    "_getMissionsBlock", 
    "_getOperationCompletionTokensCount", 
    "_getOperationCompletionTokensDescription", 
    "_getOperationOperationStateIcon", 
    "_getStatusBlock", 
    "_getTitleBlock", 
    "_getTooltipFormatter", 
    "_isOperationInProgress", 
    "_isOperationPaused", 
    "_isOperationUnavailable", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getAwardsBlock

- Kind: method
- Signature: (cls, bonuses, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getMissionsBlock

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensCount

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensDescription

- Kind: method
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationOperationStateIcon

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getStatusBlock

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getTitleBlock

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._getTooltipFormatter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationInProgress

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationPaused

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationUnavailable

- Kind: method
- Signature: (cls, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

### gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData._packBlocks

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE",

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS"
}

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONDITION", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters"
}

### gui.shared.tooltips.personal_missions.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.shared.tooltips.personal_missions.PM_BRANCH_TO_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_eventsCache", 
    "_getDescriptionBlock", 
    "_getLimiterBlock", 
    "_getTitleBlock", 
    "_getWarningBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getDescriptionBlock

- Kind: method
- Signature: (self, localizationKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getLimiterBlock

- Kind: method
- Signature: (self, localizationKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getTitleBlock

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getWarningBlock

- Kind: method
- Signature: (self, localizationKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPersonalMission"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData._getPersonalMission

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PersonalMissionsMapRegionTooltipData__getOperationOperationStateIcon", 
    "_getAndConditionsBlock", 
    "_getAwardsBlock", 
    "_getConditionsTitleBlock", 
    "_getOrConditionBlock", 
    "_getPersonalMission", 
    "_getStatusBlock", 
    "_getTitleBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._PersonalMissionsMapRegionTooltipData__getOperationOperationStateIcon

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getAndConditionsBlock

- Kind: method
- Signature: (cls, conditions, padding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getAwardsBlock

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getConditionsTitleBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getOrConditionBlock

- Kind: method
- Signature: (cls, conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getPersonalMission

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getStatusBlock

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getTitleBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
}

### gui.shared.tooltips.personal_missions.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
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

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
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

### gui.shared.tooltips.personal_missions.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

### gui.shared.tooltips.personal_missions.TOOLTIP_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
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

### gui.shared.tooltips.personal_missions.TankModuleTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankModuleTooltipData__getAvailableStatus", 
    "_TankModuleTooltipData__getNotObtainedStatus", 
    "_TankModuleTooltipData__getObtainedStatus", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getAvailableStatus

- Kind: method
- Signature: (self, pawnsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getNotObtainedStatus

- Kind: method
- Signature: (self, isAlliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getObtainedStatus

- Kind: method
- Signature: (self, isAlliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._packBlocks

- Kind: method
- Signature: (self, operationID, classifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

### gui.shared.tooltips.personal_missions.TankwomanTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TankwomanTooltipData__makeImageBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.TankwomanTooltipData._TankwomanTooltipData__makeImageBlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TankwomanTooltipData"
}

### gui.shared.tooltips.personal_missions.TankwomanTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TankwomanTooltipData"
}

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_bonusSortKey", 
    "_getBonuses", 
    "_getPreformattedTankwomanBonus", 
    "_packBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.MainOperationAwardComposer"
  ]
}

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._bonusSortKey

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getBonuses

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getPreformattedTankwomanBonus

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._packBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

### gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "POSTPONE_PERSONAL_MISSION_TOKEN", 
    "_getBonuses", 
    "_getPreformattedTankwomanBonus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.TooltipOperationAwardComposer"
  ]
}

### gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getBonuses

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer"
}

### gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getPreformattedTankwomanBonus

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer"
}

### gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip"
}

### gui.shared.tooltips.personal_missions._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.doesTextExist

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.formatCompleteCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.g_currentVehicle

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

### gui.shared.tooltips.personal_missions.getNationsFilterAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.getNationsForChain

- Kind: function
- Signature: (operation, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.getOperationStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.getPMInstalledVehDetails

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.getPersonalMissionsOperationTooltipsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.getPlayerName

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.isOperationAvailableByVehicles

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.tooltips.personal_missions.wasOperationActivatedBefore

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

- gui.shared.tooltips.personal_missions.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.AwardSheetPresenter.getIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.AwardSheetPresenter.getPawnedIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BADGES_ICONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BADGES_STRIPS_ICONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BLOCKS_TOOLTIP_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BadgeTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BadgeTooltipData._BadgeTooltipData__getImageBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BadgeTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BadgeTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BadgeTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._getInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._format (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getImages (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getTooltip (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getUniqueName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter — DECLARES_METHOD → gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getUserName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getFooterBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip — INHERITS → gui.shared.tooltips.personal_missions.FreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip._getInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip — INHERITS → gui.shared.tooltips.personal_missions.FreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetTooltip._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetTooltip._getFooterBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetTooltip._getMainBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip — INHERITS → gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip — INHERITS → gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.HANGAR_HEADER_QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.ICON_TEXT_FRAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.clear (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.init (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.start (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.stop (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IEventsCache.update (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.personal_missions.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ILobbyContext — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.personal_missions.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.personal_missions.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.LoyalServiceTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.LoyalServiceTooltipData._getDescription (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.LoyalServiceTooltipData — INHERITS → gui.shared.tooltips.personal_missions.BadgeTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.NATIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.NATIONS.all (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.NATIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.NATIONS.genetiveCase (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.NATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getAwardsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getMissionsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getTooltipFormatter (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData — INHERITS → gui.shared.tooltips.personal_missions.OperationTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getAwardsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getMissionsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensCount (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensDescription (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationOperationStateIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._getTooltipFormatter (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationInProgress (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationPaused (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationUnavailable (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters.format (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getLimiterBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getWarningBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData._getPersonalMission (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData — INHERITS → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._PersonalMissionsMapRegionTooltipData__getOperationOperationStateIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getAndConditionsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getAwardsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getConditionsTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getOrConditionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getPersonalMission (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TOOLTIP_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getAvailableStatus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getNotObtainedStatus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getObtainedStatus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TankModuleTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TankwomanTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TankwomanTooltipData._TankwomanTooltipData__makeImageBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankwomanTooltipData — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TankwomanTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankwomanTooltipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._bonusSortKey (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getPreformattedTankwomanBonus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._packBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.MainOperationAwardComposer (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer — DECLARES_METHOD → gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getPreformattedTankwomanBonus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.TooltipOperationAwardComposer (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip — DECLARES_METHOD → gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.tooltips.personal_missions — IMPORTS → gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions — IMPORTS → gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:36Z | runtime_introspection | Read-only REPL inventory: 399 symbols and 389 relationships.
