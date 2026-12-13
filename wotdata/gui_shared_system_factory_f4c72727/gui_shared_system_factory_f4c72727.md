# gui.shared.system_factory runtime API

- Module: gui.shared.system_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:33Z
- Symbols: 368
- Resources: 0

## Runtime symbols

### gui.shared.system_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 353, 
  "attribute_names": [
    "ADVANCED_CHAT_COMPONENT", 
    "AMMUNITION_PANEL_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "ARENA_DESCRIPTION", 
    "ARENA_SQUAD_FINDER", 
    "AWARD_CONTROLLER_HANDLERS", 
    "BANNER_ENTRY_POINT_LUI_RULE", 
    "BANNER_ENTRY_POINT_VALIDATOR", 
    "BATTLE_BUTTON_MANUAL_CONTROL", 
    "BATTLE_CHANEL_CONTROLLER", 
    "BATTLE_ENTRY", 
    "BATTLE_QUEUE_PROVIDER", 
    "BATTLE_REPO", 
    "BATTLE_RESULTS_STATS_SORTING", 
    "BATTLE_RESULT_PROGRESS_PRESENTER", 
    "BATTLE_RESULT_STATS_CONTROLLER", 
    "BATTLE_TIPS_CRITERIA", 
    "BATTLE_TOOLTIP_BUILDERS", 
    "BONUS_PACKER", 
    "BONUS_TOKENS", 
    "BONUS_TYPE_MODE_NAME_KWARGS", 
    "C11N_MESSAGE_LOCK_ALIASES", 
    "CAN_SELECT_PRB_ENTITY", 
    "CAROUSEL_EVENTS_ENTRIES", 
    "CLASS_TAG_GETTER", 
    "CONTEXT_MENU_COMMANDS", 
    "CONTEXT_MENU_OPTION_BUILDER", 
    "CREDITS_STATISTICS_PACKER", 
    "CUSTOMIZATION_HANGAR_AVAILABLE", 
    "CollectEventsManager", 
    "DYNAMIC_BATTLE_REPO", 
    "DYNAMIC_LOBBY_HEADER_TYPES", 
    "DYNAMIC_RANDOM_HANGAR_PRESENTERS", 
    "DYNAMIC_UMG_INFO_PAGE_PRESENTERS", 
    "DYNAMIC_UMG_INTRO_PRESENTERS", 
    "DYNAMIC_UMG_WINBACK_PRESENTERS", 
    "DYNAMIC_VIEWS_FOR_MONITORING", 
    "DYN_OBJ_CACHE", 
    "EARNED_XP_DETAILS_PACKER", 
    "EQUIPMENT_ITEMS", 
    "EQUIPMENT_TRIGGERS", 
    "FREE_XP_DETAILS_PACKER", 
    "GAMEFACE_NOTIFICATIONS", 
    "GAME_CONTROLLERS", 
    "GAME_MODE_ARENA_INFO_KEYS", 
    "GUI_ITEMS_CACHE_INVALIDATOR", 
    "GuiItemsCacheInvalidatorParams", 
    "HANGAR_DYNAMIC_GUI_PROVIDERS", 
    "HANGAR_MENU_ITEMS", 
    "HANGAR_PRESETS_READERS", 
    "HIT_DIRECTION_CONTROLLER", 
    "IGNORED_MODE_FOR_AUTO_SELECTED_VEHICLE", 
    "INGAME_HELP_PAGES_BUILDERS", 
    "LIFECYCLE_HANDLED_SUB_VIEWS", 
    "LIMITED_UI_TOKENS", 
    "LOBBY_HEADER_TAB", 
    "LOBBY_TOOLTIP_BUILDERS", 
    "LOOTBOX_AUTOOPEN_SUBFORMATTERS", 
    "LOOTBOX_INFO_PAGE", 
    "LOOTBOX_MAIN_VIEW", 
    "LOOTBOX_SYSTEM_FORMATTER", 
    "LOW_PRIORITY_WULF_WINDOWS", 
    "MESSENGER_CLIENT_FORMATTERS", 
    "MESSENGER_SERVER_FORMATTERS", 
    "MODE_HIDDEN_VEHICLES_CRITERIA", 
    "MODE_SELECTOR_ITEM", 
    "MODE_SELECTOR_TOOLTIP", 
    "NOTIFICATIONS_ACTIONS_HANDLERS", 
    "NOTIFICATIONS_LISTENERS", 
    "OPTIMIZED_VIEWS", 
    "OrderedDict", 
    "PBR_STORAGE", 
    "PBS_ENTRY_STATE", 
    "PET_SYSTEM_PROMO_INFO", 
    "POSTBATTLE_SQUAD_FINDER", 
    "POSTMORTEM_INFO_VIEW", 
    "PRB_CONDITION_ICON", 
    "PRB_INVITE_HTML_FORMATTER", 
    "PRB_MODE_NAME_KWARGS", 
    "PREBATTLE_CONTROL_MODE", 
    "PREBATTLE_HIGHLIGHTS_WINDOW", 
    "ProxyInjection", 
    "QUESTS_GROUP_SORT_FUNC", 
    "QUEST_BUILDERS", 
    "QUEST_FLAGS", 
    "QUEUE", 
    "QUEUE_ENTRY_POINT", 
    "QUEUE_MODE_NAME_KWARGS", 
    "REPLAY_MODE_TAG", 
    "REPLAY_RECORD_MAP", 
    "SCALEFORM_BATTLE_PACKAGES", 
    "SCALEFORM_COMMON_PACKAGES", 
    "SCALEFORM_LOBBY_PACKAGES", 
    "SEASON_PROVIDER_HANDLER", 
    "SENIORITY_AWARDS_BANNER_CLASS", 
    "SENIORITY_AWARDS_EXTRA_REWARDS", 
    "SENIORITY_AWARD_VIEW_CLASS", 
    "SENIORITY_VEHICLE_VIEW_CLASS", 
    "SHARED_REPO", 
    "SPECIAL_QUESTS_CHECKERS", 
    "TEAM_VOIP_SUPPORT", 
    "TOKEN_QUEST_SUBFORMATTERS", 
    "TOKEN_STYLE_RESOURCES", 
    "TRAINING_ROOM_EXTERNAL_HANDLERS", 
    "UNIT_ENTITY", 
    "UNIT_ENTITY_BY_TYPE", 
    "UNIT_ENTRY_POINT", 
    "UNIT_ENTRY_POINT_BY_TYPE", 
    "UNIT_MEMBERS_ORDER_KEY", 
    "USER_MISSION_PLUGIN", 
    "VEHICLE_READY_CHECKERS", 
    "VEHICLE_VIEW_STATE", 
    "VIEWS_FOR_MONITORING", 
    "absolute_import", 
    "collectAdvancedChatComponent", 
    "collectAllNotificationsActionsHandlers", 
    "collectAllNotificationsListeners", 
    "collectAllStorages", 
    "collectAmmunitionPanelView", 
    "collectAmmunitionSetupView", 
    "collectArenaDescrs", 
    "collectAwardControllerHandlers", 
    "collectBannerEntryPointValidator", 
    "collectBattleButtonManualControl", 
    "collectBattleChanelController", 
    "collectBattleControllerRepo", 
    "collectBattleEntry", 
    "collectBattleQueueProvider", 
    "collectBattleResultStatsCtrl", 
    "collectBattleResultsEntryState", 
    "collectBattleResultsStatsSorting", 
    "collectBattleTipsCriteria", 
    "collectBattleTooltipsBuilders", 
    "collectBonusPackers", 
    "collectBonusTokens", 
    "collectC11nMessageLockAliases", 
    "collectCanSelectPrbEntity", 
    "collectCarouselEventEntryPoints", 
    "collectCreditsStatisticsPacker", 
    "collectCustomizationHangarDecorator", 
    "collectDisplayedClassTagGetter", 
    "collectDynObjCache", 
    "collectDynamicBattleControllerRepo", 
    "collectDynamicLobbyHeaderTypes", 
    "collectDynamicPetPromoInfoPresenters", 
    "collectDynamicRandomHangarPresenters", 
    "collectDynamicUmgInfoPagePresenters", 
    "collectDynamicUmgIntroPresenters", 
    "collectDynamicUmgWinbackPresenters", 
    "collectDynamicViewsForMonitoring", 
    "collectEarnedXpDetailsPacker", 
    "collectEntryPoint", 
    "collectEquipmentItem", 
    "collectEquipmentTrigger", 
    "collectFreeXpDetailsPacker", 
    "collectGameControllers", 
    "collectGameModeArenaInfoKeys", 
    "collectGamefaceNotifications", 
    "collectGuiItemsCacheInvalidators", 
    "collectHangarDynamicGuiProviders", 
    "collectHangarPresetsReaders", 
    "collectHitDirectionController", 
    "collectIgnoredModeForAutoSelectVehicle", 
    "collectIngameHelpPagesBuilders", 
    "collectLegacyEntity", 
    "collectLegacyEntryPoint", 
    "collectLegacyEntryPointByType", 
    "collectLifecycleHandledSubViews", 
    "collectLimitedUITokens", 
    "collectLobbyContexMenuHandler", 
    "collectLobbyContexMenuOptionBuilders", 
    "collectLobbyHeaderTabs", 
    "collectLobbyTooltipsBuilders", 
    "collectLootBoxAutoOpenSubFormatters", 
    "collectLootBoxInfoPage", 
    "collectLootBoxMainView", 
    "collectLootBoxSystemFormatter", 
    "collectLowPriorityWindows", 
    "collectMenuItems", 
    "collectMessengerClientFormatter", 
    "collectMessengerServerFormatter", 
    "collectModeHiddenVehiclesCriteria", 
    "collectModeNameKwargsByBonusType", 
    "collectModeNameKwargsByPrbType", 
    "collectModeNameKwargsByQueueType", 
    "collectModeSelectorItem", 
    "collectModeSelectorTooltips", 
    "collectOptimizedViews", 
    "collectPostbattleSquadFinder", 
    "collectPostmortemInfoView", 
    "collectPrbInviteHtmlFormatter", 
    "collectPrbStorage", 
    "collectPrebattleConditionIcon", 
    "collectPrebattleCtrlMode", 
    "collectPrebattleHighlightsWindow", 
    "collectProgressionPresenters", 
    "collectQuestBuilders", 
    "collectQuestFlags", 
    "collectQuestsGroupSortingFuncs", 
    "collectQueueEntity", 
    "collectReadyVehicleChekers", 
    "collectReplayModeTag", 
    "collectReplayRecordMap", 
    "collectScaleformBattlePackages", 
    "collectScaleformLobbyPackages", 
    "collectSeasonProviderHandler", 
    "collectSeniorityAwardViewClass", 
    "collectSeniorityAwardsBannerClass", 
    "collectSeniorityAwardsExtraRewards", 
    "collectSeniorityVehicleViewClass", 
    "collectSharedControllerRepo", 
    "collectSpecialQuestsCheckers", 
    "collectSquadFinder", 
    "collectTeamVoipSupport", 
    "collectTokenQuestsSubFormatters", 
    "collectTokenStyleResources", 
    "collectTrainingRoomExternalHandlers", 
    "collectUnitEntity", 
    "collectUnitEntryPoint", 
    "collectUnitEntryPointByType", 
    "collectUnitMembersOrderKey", 
    "collectUserMissionPlugins", 
    "collectVehicleViewStates", 
    "collectViewsForMonitoring", 
    "defaultdict", 
    "namedtuple", 
    "registerAdvancedChatComponent", 
    "registerAmmunitionPanelView", 
    "registerAmmunitionSetupView", 
    "registerArenaDescrs", 
    "registerAwardControllerHandler", 
    "registerAwardControllerHandlers", 
    "registerBannerEntryPointLUIRule", 
    "registerBannerEntryPointValidator", 
    "registerBattleButtonManualControl", 
    "registerBattleChanelController", 
    "registerBattleControllerRepo",

### gui.shared.system_factory.ADVANCED_CHAT_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.AMMUNITION_PANEL_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.AMMUNITION_SETUP_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.ARENA_DESCRIPTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.ARENA_SQUAD_FINDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.AWARD_CONTROLLER_HANDLERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BANNER_ENTRY_POINT_LUI_RULE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BANNER_ENTRY_POINT_VALIDATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_BUTTON_MANUAL_CONTROL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_CHANEL_CONTROLLER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_ENTRY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_QUEUE_PROVIDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_REPO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_RESULTS_STATS_SORTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_RESULT_PROGRESS_PRESENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_RESULT_STATS_CONTROLLER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_TIPS_CRITERIA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BATTLE_TOOLTIP_BUILDERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BONUS_PACKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BONUS_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.BONUS_TYPE_MODE_NAME_KWARGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.C11N_MESSAGE_LOCK_ALIASES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CAN_SELECT_PRB_ENTITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CAROUSEL_EVENTS_ENTRIES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CLASS_TAG_GETTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CONTEXT_MENU_COMMANDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CONTEXT_MENU_OPTION_BUILDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CREDITS_STATISTICS_PACKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CUSTOMIZATION_HANGAR_AVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.CollectEventsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addListener", 
    "handleEvent", 
    "handlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.system_factory.CollectEventsManager.addListener

- Kind: method
- Signature: (self, eventID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.CollectEventsManager"
}

### gui.shared.system_factory.CollectEventsManager.handleEvent

- Kind: method
- Signature: (self, eventID, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.CollectEventsManager"
}

### gui.shared.system_factory.CollectEventsManager.handlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.CollectEventsManager"
}

### gui.shared.system_factory.DYNAMIC_BATTLE_REPO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYNAMIC_LOBBY_HEADER_TYPES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYNAMIC_RANDOM_HANGAR_PRESENTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYNAMIC_UMG_INFO_PAGE_PRESENTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYNAMIC_UMG_INTRO_PRESENTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYNAMIC_UMG_WINBACK_PRESENTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYNAMIC_VIEWS_FOR_MONITORING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.DYN_OBJ_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.EARNED_XP_DETAILS_PACKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.EQUIPMENT_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.EQUIPMENT_TRIGGERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.FREE_XP_DETAILS_PACKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.GAMEFACE_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.GAME_CONTROLLERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.GAME_MODE_ARENA_INFO_KEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.GUI_ITEMS_CACHE_INVALIDATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GuiItemsCacheInvalidatorParams(inventory, invalidate, diff)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "diff", 
    "invalidate", 
    "inventory"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GuiItemsCacheInvalidatorParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GuiItemsCacheInvalidatorParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams.diff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams.invalidate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

### gui.shared.system_factory.HANGAR_DYNAMIC_GUI_PROVIDERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.HANGAR_MENU_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.HANGAR_PRESETS_READERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.HIT_DIRECTION_CONTROLLER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.IGNORED_MODE_FOR_AUTO_SELECTED_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.INGAME_HELP_PAGES_BUILDERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LIFECYCLE_HANDLED_SUB_VIEWS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LIMITED_UI_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOBBY_HEADER_TAB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOBBY_TOOLTIP_BUILDERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOOTBOX_AUTOOPEN_SUBFORMATTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOOTBOX_INFO_PAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOOTBOX_MAIN_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOOTBOX_SYSTEM_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.LOW_PRIORITY_WULF_WINDOWS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.MESSENGER_CLIENT_FORMATTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.MESSENGER_SERVER_FORMATTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.MODE_HIDDEN_VEHICLES_CRITERIA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.MODE_SELECTOR_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.MODE_SELECTOR_TOOLTIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.NOTIFICATIONS_ACTIONS_HANDLERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.NOTIFICATIONS_LISTENERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.OPTIMIZED_VIEWS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.OrderedDict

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

### gui.shared.system_factory.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

### gui.shared.system_factory.PBR_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PBS_ENTRY_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PET_SYSTEM_PROMO_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.POSTBATTLE_SQUAD_FINDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.POSTMORTEM_INFO_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PRB_CONDITION_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PRB_INVITE_HTML_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PRB_MODE_NAME_KWARGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PREBATTLE_CONTROL_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.PREBATTLE_HIGHLIGHTS_WINDOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.ProxyInjection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.system_factory.QUESTS_GROUP_SORT_FUNC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.QUEST_BUILDERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.QUEST_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.QUEUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.QUEUE_ENTRY_POINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.QUEUE_MODE_NAME_KWARGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.REPLAY_MODE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.REPLAY_RECORD_MAP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SCALEFORM_BATTLE_PACKAGES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SCALEFORM_COMMON_PACKAGES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SCALEFORM_LOBBY_PACKAGES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SEASON_PROVIDER_HANDLER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SENIORITY_AWARDS_BANNER_CLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SENIORITY_AWARDS_EXTRA_REWARDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SENIORITY_AWARD_VIEW_CLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SENIORITY_VEHICLE_VIEW_CLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SHARED_REPO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.SPECIAL_QUESTS_CHECKERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.TEAM_VOIP_SUPPORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.TOKEN_QUEST_SUBFORMATTERS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.TOKEN_STYLE_RESOURCES

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.TRAINING_ROOM_EXTERNAL_HANDLERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.UNIT_ENTITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.UNIT_ENTITY_BY_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.UNIT_ENTRY_POINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.UNIT_ENTRY_POINT_BY_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.UNIT_MEMBERS_ORDER_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.USER_MISSION_PLUGIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.VEHICLE_READY_CHECKERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.VEHICLE_VIEW_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.VIEWS_FOR_MONITORING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.collectAdvancedChatComponent

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectAllNotificationsActionsHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectAllNotificationsListeners

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectAllStorages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectAmmunitionPanelView

- Kind: function
- Signature: (viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectAmmunitionSetupView

- Kind: function
- Signature: (viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectArenaDescrs

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectAwardControllerHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBannerEntryPointValidator

- Kind: function
- Signature: (alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleButtonManualControl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleChanelController

- Kind: function
- Signature: (battleChanelType, guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleControllerRepo

- Kind: function
- Signature: (guiType, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleEntry

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleQueueProvider

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleResultStatsCtrl

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleResultsEntryState

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleResultsStatsSorting

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleTipsCriteria

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBattleTooltipsBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBonusPackers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectBonusTokens

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectC11nMessageLockAliases

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectCanSelectPrbEntity

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectCarouselEventEntryPoints

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectCreditsStatisticsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectCustomizationHangarDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDisplayedClassTagGetter

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynObjCache

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicBattleControllerRepo

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicLobbyHeaderTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicPetPromoInfoPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicRandomHangarPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicUmgInfoPagePresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicUmgIntroPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicUmgWinbackPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectDynamicViewsForMonitoring

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectEarnedXpDetailsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectEntryPoint

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectEquipmentItem

- Kind: function
- Signature: (equipmentName, isReplay, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectEquipmentTrigger

- Kind: function
- Signature: (equipmentName, isReplay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectFreeXpDetailsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectGameControllers

- Kind: function
- Signature: (configurator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectGameModeArenaInfoKeys

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectGamefaceNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectGuiItemsCacheInvalidators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectHangarDynamicGuiProviders

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectHangarPresetsReaders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectHitDirectionController

- Kind: function
- Signature: (guiType, defaultHitDirectionType, defaultHitDirectionPlayerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectIgnoredModeForAutoSelectVehicle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectIngameHelpPagesBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLegacyEntity

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLegacyEntryPoint

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLegacyEntryPointByType

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLifecycleHandledSubViews

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLimitedUITokens

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLobbyContexMenuHandler

- Kind: function
- Signature: (optionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLobbyContexMenuOptionBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLobbyHeaderTabs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLobbyTooltipsBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLootBoxAutoOpenSubFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLootBoxInfoPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLootBoxMainView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLootBoxSystemFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectLowPriorityWindows

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectMenuItems

- Kind: function
- Signature: (hangarMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectMessengerClientFormatter

- Kind: function
- Signature: (msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectMessengerServerFormatter

- Kind: function
- Signature: (msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectModeHiddenVehiclesCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectModeNameKwargsByBonusType

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectModeNameKwargsByPrbType

- Kind: function
- Signature: (prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectModeNameKwargsByQueueType

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectModeSelectorItem

- Kind: function
- Signature: (prbActionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectModeSelectorTooltips

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectOptimizedViews

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPostbattleSquadFinder

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPostmortemInfoView

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPrbInviteHtmlFormatter

- Kind: function
- Signature: (prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPrbStorage

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPrebattleConditionIcon

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPrebattleCtrlMode

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectPrebattleHighlightsWindow

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectProgressionPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectQuestBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectQuestFlags

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectQuestsGroupSortingFuncs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectQueueEntity

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectReadyVehicleChekers

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectReplayModeTag

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectReplayRecordMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectScaleformBattlePackages

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectScaleformLobbyPackages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSeasonProviderHandler

- Kind: function
- Signature: (seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSeniorityAwardViewClass

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSeniorityAwardsBannerClass

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSeniorityAwardsExtraRewards

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSeniorityVehicleViewClass

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSharedControllerRepo

- Kind: function
- Signature: (guiType, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSpecialQuestsCheckers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectSquadFinder

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectTeamVoipSupport

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectTokenQuestsSubFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectTokenStyleResources

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectTrainingRoomExternalHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectUnitEntity

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectUnitEntryPoint

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectUnitEntryPointByType

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectUnitMembersOrderKey

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectUserMissionPlugins

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectVehicleViewStates

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.collectViewsForMonitoring

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.system_factory.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerAdvancedChatComponent

- Kind: function
- Signature: (bonusType, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerAmmunitionPanelView

- Kind: function
- Signature: (viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerAmmunitionSetupView

- Kind: function
- Signature: (viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerArenaDescrs

- Kind: function
- Signature: (guiType, arenaDescrClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerAwardControllerHandler

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerAwardControllerHandlers

- Kind: function
- Signature: (handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBannerEntryPointLUIRule

- Kind: function
- Signature: (alias, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleButtonManualControl

- Kind: function
- Signature: (queueType, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleChanelController

- Kind: function
- Signature: (guiType, battleChanelType, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleControllerRepo

- Kind: function
- Signature: (guiType, repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleEntry

- Kind: function
- Signature: (arenaGuiType, resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleQueueProvider

- Kind: function
- Signature: (queueType, providerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleResultStatsCtrl

- Kind: function
- Signature: (bonusType, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleResultsEntryState

- Kind: function
- Signature: (bonusType, pbsEntryCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleResultsStatsSorting

- Kind: function
- Signature: (bonusType, sortingKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleTipCriteria

- Kind: function
- Signature: (guiType, criteriaCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleTipsCriteria

- Kind: function
- Signature: (guiTypes, criteriaCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBattleTooltipsBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBonusPackers

- Kind: function
- Signature: (bonusName, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerBonusTokens

- Kind: function
- Signature: (bonusTokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerC11nMessageLockAliases

- Kind: function
- Signature: (alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerCanSelectPrbEntity

- Kind: function
- Signature: (queueType, itemFun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerCarouselEventEntryPoint

- Kind: function
- Signature: (viewID, viewClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerCreditsStatisticsPacker

- Kind: function
- Signature: (creditsStatisticsPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerCustomizationHangarDecorator

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDisplayedClassTagGetter

- Kind: function
- Signature: (guiType, getterFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynObjCache

- Kind: function
- Signature: (arenaGuiType, dynCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicBattleControllerRepo

- Kind: function
- Signature: (repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicLobbyHeaderTypes

- Kind: function
- Signature: (validator, lobbyHeaderType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicPetPromoInfoPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicRandomHangarPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicUmgInfoPagePresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicUmgIntroPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicUmgWinbackPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerDynamicViewsForMonitoring

- Kind: function
- Signature: (dynamicViewsForMonitoring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerEarnedXpDetailsPacker

- Kind: function
- Signature: (earnedXpDetailsPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerEquipmentItem

- Kind: function
- Signature: (equipmentName, itemCls, replayItemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerEquipmentTrigger

- Kind: function
- Signature: (equipmentPrefix, itemCls, replayItemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerFreeXpDetailsPacker

- Kind: function
- Signature: (freeXpDetailsPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerGameModeArenaInfoKeys

- Kind: function
- Signature: (guiType, gameModeSpecificKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerGuiItemsCacheInvalidators

- Kind: function
- Signature: (invalidatorsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerHangarDynamicGuiProvider

- Kind: function
- Signature: (queueType, processor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerHangarPresetsReader

- Kind: function
- Signature: (reader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerHitDirectionController

- Kind: function
- Signature: (guiType, hitDirectionType, hitDirectionPlayerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerIgnoredModeForAutoSelectVehicle

- Kind: function
- Signature: (modeFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerIngameHelpPagesBuilder

- Kind: function
- Signature: (builder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerIngameHelpPagesBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLegacyEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLegacyEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLegacyEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLifecycleHandledSubViews

- Kind: function
- Signature: (subViews)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLimitedUIToken

- Kind: function
- Signature: (tokenInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLimitedUITokens

- Kind: function
- Signature: (tokensInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLobbyContexMenuHandler

- Kind: function
- Signature: (optionID, commandHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLobbyContexMenuOptionBuilder

- Kind: function
- Signature: (optionBuilder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLobbyHeaderTab

- Kind: function
- Signature: (alias, tabInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLobbyTooltipsBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLootBoxAutoOpenSubFormatter

- Kind: function
- Signature: (formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLootBoxAutoOpenSubFormatters

- Kind: function
- Signature: (formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLootBoxInfoPage

- Kind: function
- Signature: (validator, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLootBoxMainView

- Kind: function
- Signature: (validator, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLootBoxSystemFormatter

- Kind: function
- Signature: (validator, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerLowPriorityWulfWindows

- Kind: function
- Signature: (layoutsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerMenuItems

- Kind: function
- Signature: (hangarMode, menuItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerMessengerClientFormatter

- Kind: function
- Signature: (msgType, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerMessengerServerFormatter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerModeHiddenVehiclesCriteria

- Kind: function
- Signature: (bonusType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerModeNameKwargsGetterByBonusType

- Kind: function
- Signature: (bonusType, prbModeNameKwargsKwargsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerModeNameKwargsGetterByPrb

- Kind: function
- Signature: (prbType, prbModeNameKwargsKwargsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerModeNameKwargsGetterByQueue

- Kind: function
- Signature: (queueType, queueModeNameKwargsKwargsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerModeSelectorItem

- Kind: function
- Signature: (prbActionName, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerModeSelectorTooltips

- Kind: function
- Signature: (simpleTooltipIds, contentTooltipsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerOptimizedViews

- Kind: function
- Signature: (optimizedViewsSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPostbattleSquadFinder

- Kind: function
- Signature: (guiType, squadFinderClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPostmortemInfoView

- Kind: function
- Signature: (guiType, viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPrbInviteHtmlFormatter

- Kind: function
- Signature: (prbType, formatterCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPrbInvitesHtmlFormatter

- Kind: function
- Signature: (prbTypes, formatterCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPrbStorage

- Kind: function
- Signature: (name, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPrebattleConditionIconGetter

- Kind: function
- Signature: (bonusType, prebattleConditionIconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPrebattleCtrlMode

- Kind: function
- Signature: (bonusType, controlModes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerPrebattleHighlightsWindow

- Kind: function
- Signature: (bonusType, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerProgressionPresenter

- Kind: function
- Signature: (questCategory, itemClsTuplesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerQuestBuilder

- Kind: function
- Signature: (questBuilder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerQuestBuilders

- Kind: function
- Signature: (questBuilders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerQuestFlag

- Kind: function
- Signature: (questFlagType, flagCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerQuestsGroupSortingFunc

- Kind: function
- Signature: (groupID, sortFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerQueueEntity

- Kind: function
- Signature: (queueType, queueCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerReadyVehicleChekers

- Kind: function
- Signature: (queueType, listCheckerFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerReplayModeTag

- Kind: function
- Signature: (guiType, replayModeTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerReplayRecordMap

- Kind: function
- Signature: (recordMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerScaleformBattlePackages

- Kind: function
- Signature: (guiType, packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerScaleformLobbyPackages

- Kind: function
- Signature: (packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSeasonProviderHandler

- Kind: function
- Signature: (seasonType, seasonControllerHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSeniorityAwardViewClass

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSeniorityAwardsBannerClass

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSeniorityAwardsExtraRewards

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSeniorityVehicleViewClass

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSharedControllerRepo

- Kind: function
- Signature: (guiType, repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSpecialQuestsCheckers

- Kind: function
- Signature: (name, checker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerSquadFinder

- Kind: function
- Signature: (guiType, squadFinderClass, rosterClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerTeamVoipSupport

- Kind: function
- Signature: (guiType, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerTokenQuestsSubFormatter

- Kind: function
- Signature: (formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerTokenQuestsSubFormatters

- Kind: function
- Signature: (formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerTokenStyleResources

- Kind: function
- Signature: (styleID, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerTrainingRoomExternalHandler

- Kind: function
- Signature: (guiType, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerUnitEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerUnitEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerUnitEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerUnitMembersOrderKey

- Kind: function
- Signature: (queueType, unitMembersOrderKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerUserMissionPlugins

- Kind: function
- Signature: (plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerVehicleViewState

- Kind: function
- Signature: (viewState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.registerViewsForMonitoring

- Kind: function
- Signature: (viewsForMonitoring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.system_factory.viewitems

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

- gui.shared.system_factory.CollectEventsManager — DECLARES_METHOD → gui.shared.system_factory.CollectEventsManager.addListener (Runtime class dictionary)
- gui.shared.system_factory.CollectEventsManager — DECLARES_METHOD → gui.shared.system_factory.CollectEventsManager.handleEvent (Runtime class dictionary)
- gui.shared.system_factory.CollectEventsManager — DECLARES_PROPERTY → gui.shared.system_factory.CollectEventsManager.handlers (Runtime property descriptor)
- gui.shared.system_factory.CollectEventsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — DECLARES_METHOD → gui.shared.system_factory.GuiItemsCacheInvalidatorParams._asdict (Runtime class dictionary)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — DECLARES_METHOD → gui.shared.system_factory.GuiItemsCacheInvalidatorParams._make (Runtime class dictionary)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — DECLARES_METHOD → gui.shared.system_factory.GuiItemsCacheInvalidatorParams._replace (Runtime class dictionary)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — DECLARES_PROPERTY → gui.shared.system_factory.GuiItemsCacheInvalidatorParams.diff (Runtime property descriptor)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — DECLARES_PROPERTY → gui.shared.system_factory.GuiItemsCacheInvalidatorParams.invalidate (Runtime property descriptor)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — DECLARES_PROPERTY → gui.shared.system_factory.GuiItemsCacheInvalidatorParams.inventory (Runtime property descriptor)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.clear (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.copy (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.items (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.keys (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.pop (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.update (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — DECLARES_METHOD → gui.shared.system_factory.OrderedDict.values (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.system_factory.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.system_factory.ProxyInjection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.system_factory.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.system_factory — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:33Z | runtime_introspection | Read-only REPL inventory: 368 symbols and 30 relationships.
