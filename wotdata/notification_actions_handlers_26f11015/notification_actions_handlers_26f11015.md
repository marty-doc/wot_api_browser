# notification.actions_handlers runtime API

- Module: notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:42Z
- Symbols: 972
- Resources: 0

## Runtime symbols

### notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 208, 
  "attribute_names": [
    "AcceptPrbInviteHandler", 
    "ActionHandler", 
    "AdvancedAchievementButtons", 
    "AdvancedAchievementLogger", 
    "AdvancedAchievementViewKey", 
    "ApproveFriendshipHandler", 
    "BARRACKS_CONSTANTS", 
    "BigWorld", 
    "CancelFriendshipHandler", 
    "ClaimRewardForPostProgression", 
    "ClanRulesHandler", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "DeclinePrbInviteHandler", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "FORTIFICATION_ALIASES", 
    "GUI_ITEM_TYPE", 
    "HangarSoundWebApi", 
    "IBattlePassController", 
    "IBattleResultsService", 
    "IBattleRoyaleController", 
    "IBrowserController", 
    "IChallengesController", 
    "ICollectionsSystemController", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IMapboxController", 
    "INotificationWindowController", 
    "IRankedBattlesController", 
    "IS_CHINA", 
    "ISeniorityAwardsController", 
    "IWGNPSteamAccRequestController", 
    "IWebController", 
    "IWinbackController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "NotificationPriorityLevel", 
    "NotificationsActionsHandlers", 
    "OpenCustomizationHandler", 
    "OpenPersonalMissionHandler", 
    "OpenPollHandler", 
    "PENALTY_TYPES", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "ProlongStyleRent", 
    "QUESTS_ALIASES", 
    "R", 
    "RequestResultsContext", 
    "SFViewLoadParams", 
    "SecurityLinkHandler", 
    "SelectBattleRoyaleMode", 
    "ShowBattleResultsHandler", 
    "ShowFortBattleResultsHandler", 
    "ShowRankedBattlePageHandler", 
    "ShowRankedFinalYearHandler", 
    "ShowRankedSeasonCompleteHandler", 
    "ShowRankedYearPositionHandler", 
    "SoftException", 
    "StatusTypes", 
    "SystemMessages", 
    "VIEW_ALIAS", 
    "VehicleSelectionNotificationLogger", 
    "ViewID", 
    "Views", 
    "WGNCActionsHandler", 
    "_AVAILABLE_HANDLERS", 
    "_AcceptClanAppHandler", 
    "_AcceptClanInviteHandler", 
    "_AffirmativePM3Notification", 
    "_BattleMattersTaskReminder", 
    "_ChallengesReminderNotification", 
    "_ClaimRewardPostProgression", 
    "_ClanAppHandler", 
    "_ClanInviteHandler", 
    "_DeclineClanAppHandler", 
    "_DeclineClanInviteHandler", 
    "_LootBoxSystemAutoOpenHandler", 
    "_LootBoxesAutoOpenHandler", 
    "_OpenAchievementsScreen", 
    "_OpenAdvancedAchievementsScreen", 
    "_OpenBPExtraWillEndSoon", 
    "_OpenBarracksHandler", 
    "_OpenBattlePassChapterChoiceView", 
    "_OpenBattlePassProgressionView", 
    "_OpenChapterChoiceView", 
    "_OpenCollectionEntryHandler", 
    "_OpenCollectionHandler", 
    "_OpenCollectionRenewHandler", 
    "_OpenCollectionRewardHandler", 
    "_OpenConfirmEmailHandler", 
    "_OpenCrewPostProgression", 
    "_OpenCustomizationStylesSection", 
    "_OpenDelayedReward", 
    "_OpenEpicBattlesAfterBattleWindow", 
    "_OpenEventBoardsHandler", 
    "_OpenGoldExchangeWindow", 
    "_OpenIntegratedAuction", 
    "_OpenIntegratedAuctionFinish", 
    "_OpenIntegratedAuctionStart", 
    "_OpenLootBoxSystemHandler", 
    "_OpenLootBoxesHandler", 
    "_OpenMapboxProgression", 
    "_OpenMapboxSurvey", 
    "_OpenMissingEventsHandler", 
    "_OpenNotrecruitedHandler", 
    "_OpenNotrecruitedSysMessageHandler", 
    "_OpenPM3Operation", 
    "_OpenPersonalReservesHandler", 
    "_OpenPrestigeOnboardingWindow", 
    "_OpenPrestigeVehicleStats", 
    "_OpenProgressiveRewardView", 
    "_OpenPunishmentWindowHandler", 
    "_OpenSeniorityAwardsVehicleSelection", 
    "_OpenWinbackSelectableRewardView", 
    "_OpenWinbackSelectableRewardViewFromQuest", 
    "_OpenXpExchangeWindow", 
    "_OpentBlueprintsConvertSale", 
    "_PetSystemPetAddedNotification", 
    "_ShowArenaResultHandler", 
    "_ShowClanAppUserInfoHandler", 
    "_ShowClanAppsHandler", 
    "_ShowClanInvitesHandler", 
    "_ShowClanProfileHandler", 
    "_ShowClanSettingsFromAppsHandler", 
    "_ShowClanSettingsFromInvitesHandler", 
    "_ShowClanSettingsHandler", 
    "_WotPlusExpiredNotification", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "backport", 
    "clan_ctxs", 
    "collectAllNotificationsActionsHandlers", 
    "createAdvancedAchievementsCatalogInitAchievementIDs", 
    "crewBooksViewedCache", 
    "decorators", 
    "defaultdict", 
    "dependency", 
    "events", 
    "first", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_preDefinedHosts", 
    "g_wgncProvider", 
    "getIntegratedAuctionUrl", 
    "getWotPlusShopUrl", 
    "hideWebBrowserOverlay", 
    "isExtraChapterSeen", 
    "isPostProgressionChapter", 
    "long", 
    "makeHtmlString", 
    "prbDispatcherProperty", 
    "prbInvitesProperty", 
    "proto_getter", 
    "ranked_helpers", 
    "registerNotificationsActionsHandlers", 
    "shared_events", 
    "showAcceptClanInviteDialog", 
    "showAdvancedAchievementsCatalogView", 
    "showAdvancedAchievementsView", 
    "showBanWindow", 
    "showBarracks", 
    "showBattleMatters", 
    "showBattlePass", 
    "showBlueprintsSalePage", 
    "showChallenges", 
    "showCollectionAwardsWindow", 
    "showCollectionWindow", 
    "showCollectionsMainPage", 
    "showCrewPostProgressionView", 
    "showDelayedReward", 
    "showEpicBattlesAfterBattleWindow", 
    "showExchangeFreeXPWindow", 
    "showExchangeGoldWindow", 
    "showMissionsMapboxProgression", 
    "showPenaltyWindow", 
    "showPersonalMission", 
    "showPersonalMissionMainWindow", 
    "showPetStorageView", 
    "showPrestigeOnboardingWindow", 
    "showPrestigeVehicleStats", 
    "showProgressiveRewardWindow", 
    "showRankedYearAwardWindow", 
    "showSeniorityVehicleSelectionFlow", 
    "showShop", 
    "showSteamConfirmEmailOverlay", 
    "showSubscriptionsPage", 
    "showTrophiesView", 
    "showWarningWindow", 
    "showWinbackSelectRewardView", 
    "typing", 
    "webApiCollection", 
    "wg_async", 
    "wg_await"
  ]
}

### notification.actions_handlers.AcceptPrbInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AcceptPrbInviteHandler__winbackController", 
    "getActions", 
    "getNotType", 
    "handleAction", 
    "prbDispatcher", 
    "prbInvites"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.AcceptPrbInviteHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler"
}

### notification.actions_handlers.AcceptPrbInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler"
}

### notification.actions_handlers.AcceptPrbInviteHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler"
}

### notification.actions_handlers.AcceptPrbInviteHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler"
}

### notification.actions_handlers.AcceptPrbInviteHandler.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler"
}

### notification.actions_handlers.ActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.ActionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ActionHandler"
}

### notification.actions_handlers.ActionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ActionHandler"
}

### notification.actions_handlers.ActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ActionHandler"
}

### notification.actions_handlers.AdvancedAchievementButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CATALOG", 
    "DOG_TAG_PREVIEW", 
    "GOBLET", 
    "MORE_REWARDS", 
    "TO_ACHIEVEMENT", 
    "TO_RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### notification.actions_handlers.AdvancedAchievementLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AdvancedAchievementLogger__SUBCATEGORY", 
    "_AdvancedAchievementLogger__achievementsController", 
    "_AdvancedAchievementLogger__getStateInfo", 
    "_parentViewKey", 
    "logCardClick", 
    "logCategoryClick", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

### notification.actions_handlers.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger"
}

### notification.actions_handlers.AdvancedAchievementLogger.logCardClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger"
}

### notification.actions_handlers.AdvancedAchievementLogger.logCategoryClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger"
}

### notification.actions_handlers.AdvancedAchievementLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger"
}

### notification.actions_handlers.AdvancedAchievementLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger"
}

### notification.actions_handlers.AdvancedAchievementViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CATALOG", 
    "EARNING", 
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "PLAYER_COLLECTION", 
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### notification.actions_handlers.ApproveFriendshipHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "proto"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ApproveFriendshipHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ApproveFriendshipHandler"
}

### notification.actions_handlers.ApproveFriendshipHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ApproveFriendshipHandler"
}

### notification.actions_handlers.ApproveFriendshipHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ApproveFriendshipHandler"
}

### notification.actions_handlers.BARRACKS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LOCATION_FILTERS", 
    "LOCATION_FILTER_BARRACKS", 
    "LOCATION_FILTER_BARRACKS_AND_TANKS", 
    "LOCATION_FILTER_DISMISSED", 
    "LOCATION_FILTER_NOT_RECRUITED", 
    "LOCATION_FILTER_TANKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.CancelFriendshipHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "proto"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.CancelFriendshipHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.CancelFriendshipHandler"
}

### notification.actions_handlers.CancelFriendshipHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.CancelFriendshipHandler"
}

### notification.actions_handlers.CancelFriendshipHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.CancelFriendshipHandler"
}

### notification.actions_handlers.ClaimRewardForPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### notification.actions_handlers.ClaimRewardForPostProgression._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClaimRewardForPostProgression"
}

### notification.actions_handlers.ClaimRewardForPostProgression._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClaimRewardForPostProgression"
}

### notification.actions_handlers.ClaimRewardForPostProgression._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClaimRewardForPostProgression"
}

### notification.actions_handlers.ClanRulesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ClanRulesHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClanRulesHandler"
}

### notification.actions_handlers.ClanRulesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClanRulesHandler"
}

### notification.actions_handlers.ClanRulesHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClanRulesHandler"
}

### notification.actions_handlers.CustomizationModeSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.CustomizationModes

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

### notification.actions_handlers.CustomizationTabs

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

### notification.actions_handlers.DeclinePrbInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "prbInvites"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.DeclinePrbInviteHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

### notification.actions_handlers.DeclinePrbInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

### notification.actions_handlers.DeclinePrbInviteHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

### notification.actions_handlers.DeclinePrbInviteHandler.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

### notification.actions_handlers.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_TIME", 
    "ARENA_TYPE_ID", 
    "BAN_DURATION", 
    "COMP7_IS_QUALIFICATION", 
    "COMP7_PENALTY", 
    "IS_AFK_VIOLATION", 
    "PENALTY_TYPE", 
    "PUNISHMENT_REASON"
  ], 
  "bases": []
}

### notification.actions_handlers.FORTIFICATION_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "CLAN_BATTLE_BATTLE_TODAY", 
    "CLAN_BATTLE_BATTLE_TOMORROW", 
    "CLAN_BATTLE_BEGINS", 
    "CLAN_BATTLE_DEFENCE", 
    "CLAN_BATTLE_IS_IN_BATTLE", 
    "CLAN_BATTLE_OFFENCE", 
    "DISCONNECT_VIEW_ALIAS", 
    "DISCONNECT_VIEW_LINCKAGE", 
    "FLASH_ALIASES", 
    "FORT_BATTLE_RESULTS_WINDOW_ALIAS", 
    "FORT_BATTLE_RESULTS_WINDOW_UI", 
    "FORT_BATTLE_ROOM_LIST_VIEW_PY", 
    "FORT_BATTLE_ROOM_LIST_VIEW_UI", 
    "FORT_BATTLE_ROOM_VIEW_PY", 
    "FORT_BATTLE_ROOM_VIEW_UI", 
    "FORT_BATTLE_ROOM_WINDOW_ALIAS", 
    "FORT_BATTLE_ROOM_WINDOW_UI", 
    "FORT_CLAN_BATTLE_LIST_VIEW_PY", 
    "FORT_CLAN_BATTLE_LIST_VIEW_UI", 
    "FORT_CLAN_BATTLE_ROOM_VIEW_PY", 
    "FORT_CLAN_BATTLE_ROOM_VIEW_UI", 
    "FORT_CLAN_STATISTICS_WINDOW_ALIAS", 
    "FORT_CLAN_STATISTICS_WINDOW_UI", 
    "FORT_FITTING_SELECT_POPOVER_UI", 
    "FORT_FIXED_PLAYERS_WINDOW_ALIAS", 
    "FORT_RESERVE_SELECT_POPOVER_ALIAS", 
    "FORT_VEHICLE_SELECT_POPOVER_ALIAS", 
    "FORT_VEHICLE_SELECT_POPOVER_UI", 
    "MAIN_VIEW_ALIAS", 
    "MAIN_VIEW_LINKAGE", 
    "PYTHON_ALIASES", 
    "STATES", 
    "STATE_BUILDING", 
    "STATE_FOUNDATION", 
    "STATE_FOUNDATION_DEF", 
    "STATE_TROWEL", 
    "STRONGHOLD_BATTLE_ROOM_LIST_VIEW_PY", 
    "STRONGHOLD_BATTLE_ROOM_LIST_VIEW_UI", 
    "STRONGHOLD_BATTLE_ROOM_VIEW_PY", 
    "STRONGHOLD_BATTLE_ROOM_VIEW_UI", 
    "STRONGHOLD_BATTLE_ROOM_WINDOW_ALIAS", 
    "STRONGHOLD_SEND_INVITES_WINDOW_PY", 
    "STRONGHOLD_SEND_INVITES_WINDOW_UI", 
    "STRONGHOLD_VIEW_ALIAS", 
    "STRONGHOLD_VIEW_UI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.GUI_ITEM_TYPE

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

### notification.actions_handlers.HangarSoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.HangarSoundWebApi._hangarSoundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.HangarSoundWebApi"
}

### notification.actions_handlers.HangarSoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.HangarSoundWebApi"
}

### notification.actions_handlers.HangarSoundWebApi.hangarSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.HangarSoundWebApi"
}

### notification.actions_handlers.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

### notification.actions_handlers.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

### notification.actions_handlers.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### notification.actions_handlers.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController"
}

### notification.actions_handlers.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController"
}

### notification.actions_handlers.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController"
}

### notification.actions_handlers.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController"
}

### notification.actions_handlers.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController"
}

### notification.actions_handlers.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController"
}

### notification.actions_handlers.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController"
}

### notification.actions_handlers.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IChallengesController"
}

### notification.actions_handlers.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController"
}

### notification.actions_handlers.ICustomizationService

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

### notification.actions_handlers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService"
}

### notification.actions_handlers.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IHangarSpace"
}

### notification.actions_handlers.ILobbyContext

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

### notification.actions_handlers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext"
}

### notification.actions_handlers.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

### notification.actions_handlers.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### notification.actions_handlers.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IMapboxController"
}

### notification.actions_handlers.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController"
}

### notification.actions_handlers.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### notification.actions_handlers.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController"
}

### notification.actions_handlers.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### notification.actions_handlers.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

### notification.actions_handlers.IWGNPSteamAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### notification.actions_handlers.IWGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController"
}

### notification.actions_handlers.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController"
}

### notification.actions_handlers.IWGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController"
}

### notification.actions_handlers.IWGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController"
}

### notification.actions_handlers.IWGNPSteamAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController"
}

### notification.actions_handlers.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController"
}

### notification.actions_handlers.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.actions_handlers.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWinbackController"
}

### notification.actions_handlers.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.NavigationDisabledActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

### notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

### notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

### notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

### notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

### notification.actions_handlers.NotificationPriorityLevel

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

### notification.actions_handlers.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NotificationPriorityLevel"
}

### notification.actions_handlers.NotificationsActionsHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_NotificationsActionsHandlers__multi", 
    "_NotificationsActionsHandlers__single", 
    "cleanUp", 
    "handleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.NotificationsActionsHandlers.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NotificationsActionsHandlers"
}

### notification.actions_handlers.NotificationsActionsHandlers.handleAction

- Kind: method
- Signature: (self, model, typeID, entityID, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NotificationsActionsHandlers"
}

### notification.actions_handlers.OpenCustomizationHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "service"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.OpenCustomizationHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler"
}

### notification.actions_handlers.OpenCustomizationHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler"
}

### notification.actions_handlers.OpenCustomizationHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler"
}

### notification.actions_handlers.OpenPersonalMissionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.OpenPersonalMissionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler"
}

### notification.actions_handlers.OpenPersonalMissionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler"
}

### notification.actions_handlers.OpenPersonalMissionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler"
}

### notification.actions_handlers.OpenPollHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenPollHandler__doOpen", 
    "browserCtrl", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.OpenPollHandler._OpenPollHandler__doOpen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

### notification.actions_handlers.OpenPollHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

### notification.actions_handlers.OpenPollHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

### notification.actions_handlers.OpenPollHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

### notification.actions_handlers.PENALTY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### notification.actions_handlers.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### notification.actions_handlers.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.ProlongStyleRent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "service"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ProlongStyleRent.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ProlongStyleRent"
}

### notification.actions_handlers.ProlongStyleRent.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ProlongStyleRent"
}

### notification.actions_handlers.ProlongStyleRent.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ProlongStyleRent"
}

### notification.actions_handlers.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.RequestResultsContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RequestResultsContext__arenaBonusType", 
    "_RequestResultsContext__arenaUniqueID", 
    "_RequestResultsContext__resetCache", 
    "_RequestResultsContext__showIfPosted", 
    "_RequestResultsContext__showImmediately", 
    "getArenaBonusType", 
    "getArenaUniqueID", 
    "needToShowIfPosted", 
    "needToShowImmediately", 
    "resetCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.RequestResultsContext.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext"
}

### notification.actions_handlers.RequestResultsContext.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext"
}

### notification.actions_handlers.RequestResultsContext.needToShowIfPosted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext"
}

### notification.actions_handlers.RequestResultsContext.needToShowImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext"
}

### notification.actions_handlers.RequestResultsContext.resetCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext"
}

### notification.actions_handlers.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### notification.actions_handlers.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.SFViewLoadParams"
}

### notification.actions_handlers.SecurityLinkHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.SecurityLinkHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SecurityLinkHandler"
}

### notification.actions_handlers.SecurityLinkHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SecurityLinkHandler"
}

### notification.actions_handlers.SecurityLinkHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SecurityLinkHandler"
}

### notification.actions_handlers.SelectBattleRoyaleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "battleRoyale", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.SelectBattleRoyaleMode.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode"
}

### notification.actions_handlers.SelectBattleRoyaleMode.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode"
}

### notification.actions_handlers.SelectBattleRoyaleMode.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode"
}

### notification.actions_handlers.ShowBattleResultsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_canNavigate", 
    "_showWindow", 
    "_updateNotification", 
    "battleResults", 
    "getActions"
  ], 
  "bases": [
    "notification.actions_handlers._ShowArenaResultHandler"
  ]
}

### notification.actions_handlers.ShowBattleResultsHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler"
}

### notification.actions_handlers.ShowBattleResultsHandler._showWindow

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler"
}

### notification.actions_handlers.ShowBattleResultsHandler._updateNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler"
}

### notification.actions_handlers.ShowBattleResultsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler"
}

### notification.actions_handlers.ShowFortBattleResultsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_showWindow", 
    "_updateNotification", 
    "getActions"
  ], 
  "bases": [
    "notification.actions_handlers._ShowArenaResultHandler"
  ]
}

### notification.actions_handlers.ShowFortBattleResultsHandler._showWindow

- Kind: method
- Signature: (self, notification, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowFortBattleResultsHandler"
}

### notification.actions_handlers.ShowFortBattleResultsHandler._updateNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowFortBattleResultsHandler"
}

### notification.actions_handlers.ShowFortBattleResultsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowFortBattleResultsHandler"
}

### notification.actions_handlers.ShowRankedBattlePageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowRankedBattlePageHandler__rankedController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ShowRankedBattlePageHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler"
}

### notification.actions_handlers.ShowRankedBattlePageHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler"
}

### notification.actions_handlers.ShowRankedBattlePageHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler"
}

### notification.actions_handlers.ShowRankedFinalYearHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowRankedFinalYearHandler__showFinalAward", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ShowRankedFinalYearHandler._ShowRankedFinalYearHandler__showFinalAward

- Kind: method
- Signature: (self, questID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler"
}

### notification.actions_handlers.ShowRankedFinalYearHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler"
}

### notification.actions_handlers.ShowRankedFinalYearHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler"
}

### notification.actions_handlers.ShowRankedFinalYearHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler"
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ShowRankedSeasonCompleteHandler__showSeasonAward", 
    "getActions", 
    "getNotType", 
    "handleAction", 
    "rankedController"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler._ShowRankedSeasonCompleteHandler__showSeasonAward

- Kind: method
- Signature: (self, quest, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler"
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler"
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler"
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler"
}

### notification.actions_handlers.ShowRankedYearPositionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.ShowRankedYearPositionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedYearPositionHandler"
}

### notification.actions_handlers.ShowRankedYearPositionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedYearPositionHandler"
}

### notification.actions_handlers.ShowRankedYearPositionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedYearPositionHandler"
}

### notification.actions_handlers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### notification.actions_handlers.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### notification.actions_handlers.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### notification.actions_handlers.VehicleSelectionNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### notification.actions_handlers.VehicleSelectionNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.VehicleSelectionNotificationLogger"
}

### notification.actions_handlers.VehicleSelectionNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.VehicleSelectionNotificationLogger"
}

### notification.actions_handlers.ViewID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### notification.actions_handlers.Views

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

### notification.actions_handlers.WGNCActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WGNCActionsHandler__showMessage", 
    "_canNavigate", 
    "getNotType", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers.WGNCActionsHandler._WGNCActionsHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

### notification.actions_handlers.WGNCActionsHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

### notification.actions_handlers.WGNCActionsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

### notification.actions_handlers.WGNCActionsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

### notification.actions_handlers.WGNCActionsHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

### notification.actions_handlers._AcceptClanAppHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanAppHandler"
  ]
}

### notification.actions_handlers._AcceptClanAppHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanAppHandler"
}

### notification.actions_handlers._AcceptClanAppHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanAppHandler"
}

### notification.actions_handlers._AcceptClanAppHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanAppHandler"
}

### notification.actions_handlers._AcceptClanInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanInviteHandler"
  ]
}

### notification.actions_handlers._AcceptClanInviteHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler"
}

### notification.actions_handlers._AcceptClanInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler"
}

### notification.actions_handlers._AcceptClanInviteHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler"
}

### notification.actions_handlers._AffirmativePM3Notification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._AffirmativePM3Notification.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AffirmativePM3Notification"
}

### notification.actions_handlers._AffirmativePM3Notification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AffirmativePM3Notification"
}

### notification.actions_handlers._AffirmativePM3Notification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AffirmativePM3Notification"
}

### notification.actions_handlers._BattleMattersTaskReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._BattleMattersTaskReminder.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._BattleMattersTaskReminder"
}

### notification.actions_handlers._BattleMattersTaskReminder.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._BattleMattersTaskReminder"
}

### notification.actions_handlers._BattleMattersTaskReminder.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._BattleMattersTaskReminder"
}

### notification.actions_handlers._ChallengesReminderNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChallengesReminderNotification__challenges", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._ChallengesReminderNotification.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ChallengesReminderNotification"
}

### notification.actions_handlers._ChallengesReminderNotification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ChallengesReminderNotification"
}

### notification.actions_handlers._ChallengesReminderNotification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ChallengesReminderNotification"
}

### notification.actions_handlers._ClaimRewardPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ClaimRewardPostProgression__lobbyContext", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._ClaimRewardPostProgression.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClaimRewardPostProgression"
}

### notification.actions_handlers._ClaimRewardPostProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClaimRewardPostProgression"
}

### notification.actions_handlers._ClaimRewardPostProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClaimRewardPostProgression"
}

### notification.actions_handlers._ClanAppHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAccountID", 
    "_getApplicationID", 
    "clanCtrl"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._ClanAppHandler._getAccountID

- Kind: method
- Signature: (self, model, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClanAppHandler"
}

### notification.actions_handlers._ClanAppHandler._getApplicationID

- Kind: method
- Signature: (self, model, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClanAppHandler"
}

### notification.actions_handlers._ClanInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInviteID", 
    "clanCtrl"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._ClanInviteHandler._getInviteID

- Kind: method
- Signature: (self, model, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClanInviteHandler"
}

### notification.actions_handlers._DeclineClanAppHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanAppHandler"
  ]
}

### notification.actions_handlers._DeclineClanAppHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler"
}

### notification.actions_handlers._DeclineClanAppHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler"
}

### notification.actions_handlers._DeclineClanAppHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler"
}

### notification.actions_handlers._DeclineClanInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanInviteHandler"
  ]
}

### notification.actions_handlers._DeclineClanInviteHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler"
}

### notification.actions_handlers._DeclineClanInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler"
}

### notification.actions_handlers._DeclineClanInviteHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler"
}

### notification.actions_handlers._LootBoxSystemAutoOpenHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._LootBoxSystemAutoOpenHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxSystemAutoOpenHandler"
}

### notification.actions_handlers._LootBoxSystemAutoOpenHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxSystemAutoOpenHandler"
}

### notification.actions_handlers._LootBoxSystemAutoOpenHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxSystemAutoOpenHandler"
}

### notification.actions_handlers._LootBoxesAutoOpenHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._LootBoxesAutoOpenHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler"
}

### notification.actions_handlers._LootBoxesAutoOpenHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler"
}

### notification.actions_handlers._LootBoxesAutoOpenHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler"
}

### notification.actions_handlers._OpenAchievementsScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenAchievementsScreen.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAchievementsScreen"
}

### notification.actions_handlers._OpenAchievementsScreen.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAchievementsScreen"
}

### notification.actions_handlers._OpenAchievementsScreen.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAchievementsScreen"
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAdvancedAchievementsScreen"
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAdvancedAchievementsScreen"
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAdvancedAchievementsScreen"
}

### notification.actions_handlers._OpenBPExtraWillEndSoon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenBPExtraWillEndSoon__battlePassController", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenBPExtraWillEndSoon.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBPExtraWillEndSoon"
}

### notification.actions_handlers._OpenBPExtraWillEndSoon.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBPExtraWillEndSoon"
}

### notification.actions_handlers._OpenBPExtraWillEndSoon.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBPExtraWillEndSoon"
}

### notification.actions_handlers._OpenBarracksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenBarracksHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBarracksHandler"
}

### notification.actions_handlers._OpenBarracksHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBarracksHandler"
}

### notification.actions_handlers._OpenBarracksHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBarracksHandler"
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView"
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView"
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView"
}

### notification.actions_handlers._OpenBattlePassProgressionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenBattlePassProgressionView__battlePass", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenBattlePassProgressionView.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView"
}

### notification.actions_handlers._OpenBattlePassProgressionView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView"
}

### notification.actions_handlers._OpenBattlePassProgressionView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView"
}

### notification.actions_handlers._OpenChapterChoiceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenBattlePassProgressionView"
  ]
}

### notification.actions_handlers._OpenChapterChoiceView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenChapterChoiceView"
}

### notification.actions_handlers._OpenCollectionEntryHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenCollectionEntryHandler__collections", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenCollectionHandler"
  ]
}

### notification.actions_handlers._OpenCollectionEntryHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionEntryHandler"
}

### notification.actions_handlers._OpenCollectionEntryHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionEntryHandler"
}

### notification.actions_handlers._OpenCollectionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenCollectionHandler__collections", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenCollectionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionHandler"
}

### notification.actions_handlers._OpenCollectionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionHandler"
}

### notification.actions_handlers._OpenCollectionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionHandler"
}

### notification.actions_handlers._OpenCollectionRenewHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenCollectionRenewHandler__collections", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenCollectionHandler"
  ]
}

### notification.actions_handlers._OpenCollectionRenewHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRenewHandler"
}

### notification.actions_handlers._OpenCollectionRenewHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRenewHandler"
}

### notification.actions_handlers._OpenCollectionRewardHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenCollectionRewardHandler__collections", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenCollectionRewardHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler"
}

### notification.actions_handlers._OpenCollectionRewardHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler"
}

### notification.actions_handlers._OpenCollectionRewardHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler"
}

### notification.actions_handlers._OpenConfirmEmailHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenConfirmEmailHandler__wgnpSteamAccCtrl", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenConfirmEmailHandler.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenConfirmEmailHandler"
}

### notification.actions_handlers._OpenConfirmEmailHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenConfirmEmailHandler"
}

### notification.actions_handlers._OpenConfirmEmailHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenConfirmEmailHandler"
}

### notification.actions_handlers._OpenCrewPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenCrewPostProgression__lobbyContext", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenCrewPostProgression.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCrewPostProgression"
}

### notification.actions_handlers._OpenCrewPostProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCrewPostProgression"
}

### notification.actions_handlers._OpenCrewPostProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCrewPostProgression"
}

### notification.actions_handlers._OpenCustomizationStylesSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenCustomizationStylesSection__customizationService", 
    "_OpenCustomizationStylesSection__hangarSpace", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenCustomizationStylesSection.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCustomizationStylesSection"
}

### notification.actions_handlers._OpenCustomizationStylesSection.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCustomizationStylesSection"
}

### notification.actions_handlers._OpenCustomizationStylesSection.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCustomizationStylesSection"
}

### notification.actions_handlers._OpenDelayedReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenDelayedReward.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenDelayedReward"
}

### notification.actions_handlers._OpenDelayedReward.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenDelayedReward"
}

### notification.actions_handlers._OpenDelayedReward.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenDelayedReward"
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEpicBattlesAfterBattleWindow"
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEpicBattlesAfterBattleWindow"
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEpicBattlesAfterBattleWindow"
}

### notification.actions_handlers._OpenEventBoardsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._OpenEventBoardsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEventBoardsHandler"
}

### notification.actions_handlers._OpenEventBoardsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEventBoardsHandler"
}

### notification.actions_handlers._OpenEventBoardsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEventBoardsHandler"
}

### notification.actions_handlers._OpenGoldExchangeWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenGoldExchangeWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow"
}

### notification.actions_handlers._OpenGoldExchangeWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow"
}

### notification.actions_handlers._OpenGoldExchangeWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow"
}

### notification.actions_handlers._OpenIntegratedAuction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenIntegratedAuction.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuction"
}

### notification.actions_handlers._OpenIntegratedAuction.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuction"
}

### notification.actions_handlers._OpenIntegratedAuction.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuction"
}

### notification.actions_handlers._OpenIntegratedAuctionFinish

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenIntegratedAuction"
  ]
}

### notification.actions_handlers._OpenIntegratedAuctionFinish.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionFinish"
}

### notification.actions_handlers._OpenIntegratedAuctionFinish.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionFinish"
}

### notification.actions_handlers._OpenIntegratedAuctionStart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenIntegratedAuction"
  ]
}

### notification.actions_handlers._OpenIntegratedAuctionStart.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionStart"
}

### notification.actions_handlers._OpenIntegratedAuctionStart.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionStart"
}

### notification.actions_handlers._OpenLootBoxSystemHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_lootBoxes", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenLootBoxSystemHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler"
}

### notification.actions_handlers._OpenLootBoxSystemHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler"
}

### notification.actions_handlers._OpenLootBoxSystemHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler"
}

### notification.actions_handlers._OpenLootBoxesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenLootBoxesHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler"
}

### notification.actions_handlers._OpenLootBoxesHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler"
}

### notification.actions_handlers._OpenLootBoxesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler"
}

### notification.actions_handlers._OpenMapboxProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenMapboxProgression.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxProgression"
}

### notification.actions_handlers._OpenMapboxProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxProgression"
}

### notification.actions_handlers._OpenMapboxProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxProgression"
}

### notification.actions_handlers._OpenMapboxSurvey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenMapboxSurvey__mapboxCtrl", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenMapboxSurvey.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxSurvey"
}

### notification.actions_handlers._OpenMapboxSurvey.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxSurvey"
}

### notification.actions_handlers._OpenMapboxSurvey.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxSurvey"
}

### notification.actions_handlers._OpenMissingEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenMissingEventsHandler__notification", 
    "_OpenMissingEventsHandler__showErrorMessage", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._OpenMissingEventsHandler._OpenMissingEventsHandler__showErrorMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler"
}

### notification.actions_handlers._OpenMissingEventsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler"
}

### notification.actions_handlers._OpenMissingEventsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler"
}

### notification.actions_handlers._OpenMissingEventsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler"
}

### notification.actions_handlers._OpenNotrecruitedHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenNotrecruitedHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenNotrecruitedHandler"
}

### notification.actions_handlers._OpenNotrecruitedHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenNotrecruitedHandler"
}

### notification.actions_handlers._OpenNotrecruitedHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenNotrecruitedHandler"
}

### notification.actions_handlers._OpenNotrecruitedSysMessageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenNotrecruitedHandler"
  ]
}

### notification.actions_handlers._OpenNotrecruitedSysMessageHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenNotrecruitedSysMessageHandler"
}

### notification.actions_handlers._OpenPM3Operation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenPM3Operation.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPM3Operation"
}

### notification.actions_handlers._OpenPM3Operation.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPM3Operation"
}

### notification.actions_handlers._OpenPM3Operation.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPM3Operation"
}

### notification.actions_handlers._OpenPersonalReservesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenPersonalReservesHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler"
}

### notification.actions_handlers._OpenPersonalReservesHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler"
}

### notification.actions_handlers._OpenPersonalReservesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler"
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeOnboardingWindow"
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeOnboardingWindow"
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeOnboardingWindow"
}

### notification.actions_handlers._OpenPrestigeVehicleStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenPrestigeVehicleStats__lobbyContext", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenPrestigeVehicleStats.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeVehicleStats"
}

### notification.actions_handlers._OpenPrestigeVehicleStats.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeVehicleStats"
}

### notification.actions_handlers._OpenPrestigeVehicleStats.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeVehicleStats"
}

### notification.actions_handlers._OpenProgressiveRewardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenProgressiveRewardView.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenProgressiveRewardView"
}

### notification.actions_handlers._OpenProgressiveRewardView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenProgressiveRewardView"
}

### notification.actions_handlers._OpenProgressiveRewardView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenProgressiveRewardView"
}

### notification.actions_handlers._OpenPunishmentWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._OpenPunishmentWindowHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPunishmentWindowHandler"
}

### notification.actions_handlers._OpenPunishmentWindowHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPunishmentWindowHandler"
}

### notification.actions_handlers._OpenPunishmentWindowHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPunishmentWindowHandler"
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OpenSeniorityAwardsVehicleSelection__seniorityAwardCtrl", 
    "_OpenSeniorityAwardsVehicleSelection__uiVehicleSelectionNotificationLogger", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenSeniorityAwardsVehicleSelection"
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenSeniorityAwardsVehicleSelection"
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenSeniorityAwardsVehicleSelection"
}

### notification.actions_handlers._OpenWinbackSelectableRewardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenWinbackSelectableRewardView.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardView"
}

### notification.actions_handlers._OpenWinbackSelectableRewardView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardView"
}

### notification.actions_handlers._OpenWinbackSelectableRewardView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardView"
}

### notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenWinbackSelectableRewardView"
  ]
}

### notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest"
}

### notification.actions_handlers._OpenXpExchangeWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpenXpExchangeWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenXpExchangeWindow"
}

### notification.actions_handlers._OpenXpExchangeWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenXpExchangeWindow"
}

### notification.actions_handlers._OpenXpExchangeWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenXpExchangeWindow"
}

### notification.actions_handlers._OpentBlueprintsConvertSale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._OpentBlueprintsConvertSale.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpentBlueprintsConvertSale"
}

### notification.actions_handlers._OpentBlueprintsConvertSale.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpentBlueprintsConvertSale"
}

### notification.actions_handlers._OpentBlueprintsConvertSale.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpentBlueprintsConvertSale"
}

### notification.actions_handlers._PetSystemPetAddedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._PetSystemPetAddedNotification.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._PetSystemPetAddedNotification"
}

### notification.actions_handlers._PetSystemPetAddedNotification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._PetSystemPetAddedNotification"
}

### notification.actions_handlers._PetSystemPetAddedNotification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._PetSystemPetAddedNotification"
}

### notification.actions_handlers._ShowArenaResultHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_showI18nMessage", 
    "_showWindow", 
    "_updateNotification", 
    "getNotType", 
    "handleAction", 
    "proto"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._ShowArenaResultHandler._showI18nMessage

- Kind: method
- Signature: (self, key, msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

### notification.actions_handlers._ShowArenaResultHandler._showWindow

- Kind: method
- Signature: (self, notification, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

### notification.actions_handlers._ShowArenaResultHandler._updateNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

### notification.actions_handlers._ShowArenaResultHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

### notification.actions_handlers._ShowArenaResultHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

### notification.actions_handlers._ShowClanAppUserInfoHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanAppHandler"
  ]
}

### notification.actions_handlers._ShowClanAppUserInfoHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppUserInfoHandler"
}

### notification.actions_handlers._ShowClanAppUserInfoHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppUserInfoHandler"
}

### notification.actions_handlers._ShowClanAppUserInfoHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppUserInfoHandler"
}

### notification.actions_handlers._ShowClanAppsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._ShowClanAppsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppsHandler"
}

### notification.actions_handlers._ShowClanAppsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppsHandler"
}

### notification.actions_handlers._ShowClanAppsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppsHandler"
}

### notification.actions_handlers._ShowClanInvitesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._ShowClanInvitesHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanInvitesHandler"
}

### notification.actions_handlers._ShowClanInvitesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanInvitesHandler"
}

### notification.actions_handlers._ShowClanInvitesHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanInvitesHandler"
}

### notification.actions_handlers._ShowClanProfileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._ShowClanProfileHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanProfileHandler"
}

### notification.actions_handlers._ShowClanProfileHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanProfileHandler"
}

### notification.actions_handlers._ShowClanProfileHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanProfileHandler"
}

### notification.actions_handlers._ShowClanSettingsFromAppsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._ShowClanSettingsHandler"
  ]
}

### notification.actions_handlers._ShowClanSettingsFromAppsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanSettingsFromAppsHandler"
}

### notification.actions_handlers._ShowClanSettingsFromInvitesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._ShowClanSettingsHandler"
  ]
}

### notification.actions_handlers._ShowClanSettingsFromInvitesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanSettingsFromInvitesHandler"
}

### notification.actions_handlers._ShowClanSettingsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getActions", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### notification.actions_handlers._ShowClanSettingsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanSettingsHandler"
}

### notification.actions_handlers._ShowClanSettingsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanSettingsHandler"
}

### notification.actions_handlers._WotPlusExpiredNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### notification.actions_handlers._WotPlusExpiredNotification.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._WotPlusExpiredNotification"
}

### notification.actions_handlers._WotPlusExpiredNotification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._WotPlusExpiredNotification"
}

### notification.actions_handlers._WotPlusExpiredNotification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._WotPlusExpiredNotification"
}

### notification.actions_handlers.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.collectAllNotificationsActionsHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.createAdvancedAchievementsCatalogInitAchievementIDs

- Kind: function
- Signature: (achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.crewBooksViewedCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.defaultdict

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

### notification.actions_handlers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.g_currentVehicle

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

### notification.actions_handlers.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### notification.actions_handlers.getIntegratedAuctionUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.getWotPlusShopUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.hideWebBrowserOverlay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.isExtraChapterSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.actions_handlers.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### notification.actions_handlers.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### notification.actions_handlers.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### notification.actions_handlers.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.proto_getter"
}

### notification.actions_handlers.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showAcceptClanInviteDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showAdvancedAchievementsCatalogView

- Kind: function
- Signature: (initAchievementIDs, achievementCategory, closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showAdvancedAchievementsView

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showBanWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showBarracks

- Kind: function
- Signature: (location=, nationID=, tankType=, role=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showBattleMatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showBattlePass

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showBlueprintsSalePage

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showChallenges

- Kind: function
- Signature: (challengeID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showCollectionAwardsWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showCollectionWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showCollectionsMainPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showCrewPostProgressionView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showDelayedReward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showEpicBattlesAfterBattleWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showExchangeFreeXPWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showExchangeGoldWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showMissionsMapboxProgression

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showPenaltyWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showPersonalMission

- Kind: function
- Signature: (missionID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showPersonalMissionMainWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showPetStorageView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showPrestigeOnboardingWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showPrestigeVehicleStats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showProgressiveRewardWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showRankedYearAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showSeniorityVehicleSelectionFlow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showShop

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showSteamConfirmEmailOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showSubscriptionsPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showTrophiesView

- Kind: function
- Signature: (closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showWarningWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.showWinbackSelectRewardView

- Kind: function
- Signature: (selectableBonusTokens=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.actions_handlers.wg_await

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

- notification.actions_handlers.AcceptPrbInviteHandler — DECLARES_METHOD → notification.actions_handlers.AcceptPrbInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler — DECLARES_METHOD → notification.actions_handlers.AcceptPrbInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler — DECLARES_METHOD → notification.actions_handlers.AcceptPrbInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler — DECLARES_PROPERTY → notification.actions_handlers.AcceptPrbInviteHandler.prbDispatcher (Runtime property descriptor)
- notification.actions_handlers.AcceptPrbInviteHandler — DECLARES_PROPERTY → notification.actions_handlers.AcceptPrbInviteHandler.prbInvites (Runtime property descriptor)
- notification.actions_handlers.AcceptPrbInviteHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ActionHandler — DECLARES_METHOD → notification.actions_handlers.ActionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ActionHandler — DECLARES_METHOD → notification.actions_handlers.ActionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ActionHandler — DECLARES_METHOD → notification.actions_handlers.ActionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ActionHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.AdvancedAchievementButtons — INHERITS → enum.Enum (Runtime class __bases__)
- notification.actions_handlers.AdvancedAchievementLogger — DECLARES_METHOD → notification.actions_handlers.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger — DECLARES_METHOD → notification.actions_handlers.AdvancedAchievementLogger.logCardClick (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger — DECLARES_METHOD → notification.actions_handlers.AdvancedAchievementLogger.logCategoryClick (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger — DECLARES_METHOD → notification.actions_handlers.AdvancedAchievementLogger.logClick (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger — DECLARES_METHOD → notification.actions_handlers.AdvancedAchievementLogger.onViewOpen (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger — INHERITS → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- notification.actions_handlers.AdvancedAchievementViewKey — INHERITS → enum.Enum (Runtime class __bases__)
- notification.actions_handlers.ApproveFriendshipHandler — DECLARES_METHOD → notification.actions_handlers.ApproveFriendshipHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ApproveFriendshipHandler — DECLARES_METHOD → notification.actions_handlers.ApproveFriendshipHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ApproveFriendshipHandler — DECLARES_METHOD → notification.actions_handlers.ApproveFriendshipHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ApproveFriendshipHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.BARRACKS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.CancelFriendshipHandler — DECLARES_METHOD → notification.actions_handlers.CancelFriendshipHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.CancelFriendshipHandler — DECLARES_METHOD → notification.actions_handlers.CancelFriendshipHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.CancelFriendshipHandler — DECLARES_METHOD → notification.actions_handlers.CancelFriendshipHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.CancelFriendshipHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ClaimRewardForPostProgression — DECLARES_METHOD → notification.actions_handlers.ClaimRewardForPostProgression._errorHandler (Runtime class dictionary)
- notification.actions_handlers.ClaimRewardForPostProgression — DECLARES_METHOD → notification.actions_handlers.ClaimRewardForPostProgression._request (Runtime class dictionary)
- notification.actions_handlers.ClaimRewardForPostProgression — DECLARES_METHOD → notification.actions_handlers.ClaimRewardForPostProgression._successHandler (Runtime class dictionary)
- notification.actions_handlers.ClaimRewardForPostProgression — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- notification.actions_handlers.ClanRulesHandler — DECLARES_METHOD → notification.actions_handlers.ClanRulesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ClanRulesHandler — DECLARES_METHOD → notification.actions_handlers.ClanRulesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ClanRulesHandler — DECLARES_METHOD → notification.actions_handlers.ClanRulesHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ClanRulesHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.CustomizationModeSource — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.DeclinePrbInviteHandler — DECLARES_METHOD → notification.actions_handlers.DeclinePrbInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.DeclinePrbInviteHandler — DECLARES_METHOD → notification.actions_handlers.DeclinePrbInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.DeclinePrbInviteHandler — DECLARES_METHOD → notification.actions_handlers.DeclinePrbInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.DeclinePrbInviteHandler — DECLARES_PROPERTY → notification.actions_handlers.DeclinePrbInviteHandler.prbInvites (Runtime property descriptor)
- notification.actions_handlers.DeclinePrbInviteHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.FORTIFICATION_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.actions_handlers.HangarSoundWebApi — DECLARES_METHOD → notification.actions_handlers.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- notification.actions_handlers.HangarSoundWebApi — DECLARES_METHOD → notification.actions_handlers.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- notification.actions_handlers.HangarSoundWebApi — DECLARES_METHOD → notification.actions_handlers.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- notification.actions_handlers.HangarSoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.activateChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterState (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getFreePoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSeasonID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSingleAward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getState (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.hasExtra (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isActive (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isBought (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isChapterActive (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isChapterExists (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isCompleted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isDisabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isHoliday (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isPaused (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isRareLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isVisible (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — DECLARES_METHOD → notification.actions_handlers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.clear (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.fini (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.getResultsVO (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.init (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.postResult (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.requestEmblem (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.requestResults (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — DECLARES_METHOD → notification.actions_handlers.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.fightClick (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getModeState (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getQuests (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getStats (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isActive (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_METHOD → notification.actions_handlers.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController — DECLARES_PROPERTY → notification.actions_handlers.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- notification.actions_handlers.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.actions_handlers.IBrowserController — DECLARES_METHOD → notification.actions_handlers.IBrowserController.addFilterHandler (Runtime class dictionary)
- notification.actions_handlers.IBrowserController — DECLARES_METHOD → notification.actions_handlers.IBrowserController.delBrowser (Runtime class dictionary)
- notification.actions_handlers.IBrowserController — DECLARES_METHOD → notification.actions_handlers.IBrowserController.getAllBrowsers (Runtime class dictionary)
- notification.actions_handlers.IBrowserController — DECLARES_METHOD → notification.actions_handlers.IBrowserController.getBrowser (Runtime class dictionary)
- notification.actions_handlers.IBrowserController — DECLARES_METHOD → notification.actions_handlers.IBrowserController.load (Runtime class dictionary)
- notification.actions_handlers.IBrowserController — DECLARES_METHOD → notification.actions_handlers.IBrowserController.removeFilterHandler (Runtime class dictionary)
- notification.actions_handlers.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.activateChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.availableChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getChallengeProgress (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getSortedChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.iterChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.restartChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_METHOD → notification.actions_handlers.IChallengesController.surrenderChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController — DECLARES_PROPERTY → notification.actions_handlers.IChallengesController.activeChallengeID (Runtime property descriptor)
- notification.actions_handlers.IChallengesController — DECLARES_PROPERTY → notification.actions_handlers.IChallengesController.isEnabled (Runtime property descriptor)
- notification.actions_handlers.IChallengesController — DECLARES_PROPERTY → notification.actions_handlers.IChallengesController.systemConfig (Runtime property descriptor)
- notification.actions_handlers.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getCollection (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getCollections (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_METHOD → notification.actions_handlers.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController — DECLARES_PROPERTY → notification.actions_handlers.ICollectionsSystemController.cache (Runtime property descriptor)
- notification.actions_handlers.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.fini (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getItems (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.init (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_METHOD → notification.actions_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService — DECLARES_PROPERTY → notification.actions_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- notification.actions_handlers.ICustomizationService — DECLARES_PROPERTY → notification.actions_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- notification.actions_handlers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.destroy (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.getAnchorParams (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.init (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.refreshSpace (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.removeVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.spaceLoading (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.updateVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_METHOD → notification.actions_handlers.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.inited (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.isModelLoaded (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.isPremium (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.space (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.spaceID (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.spaceInited (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.spacePath (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.videoCameraController (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — DECLARES_PROPERTY → notification.actions_handlers.IHangarSpace.visibilityMask (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.clear (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.update (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_METHOD → notification.actions_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext — DECLARES_PROPERTY → notification.actions_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.actions_handlers.ILobbyContext — DECLARES_PROPERTY → notification.actions_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.actions_handlers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBox (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getSetting (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.isActive (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.setSetting (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_METHOD → notification.actions_handlers.ILootBoxSystemController.useStats (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_PROPERTY → notification.actions_handlers.ILootBoxSystemController.eventNames (Runtime property descriptor)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_PROPERTY → notification.actions_handlers.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- notification.actions_handlers.ILootBoxSystemController — DECLARES_PROPERTY → notification.actions_handlers.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- notification.actions_handlers.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.addProgressionListener (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.addVisitedMap (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.getAlertBlock (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.getModeSettings (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.getProgressionData (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.isActive (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.isMapVisited (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.isMapboxMode (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.removeProgressionListener (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_METHOD → notification.actions_handlers.IMapboxController.showSurvey (Runtime class dictionary)
- notification.actions_handlers.IMapboxController — DECLARES_PROPERTY → notification.actions_handlers.IMapboxController.surveyManager (Runtime property descriptor)
- notification.actions_handlers.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.append (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.clear (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.hasLock (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.hasWindow (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.isExecuting (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.lock (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.postponeActive (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.releasePostponed (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_METHOD → notification.actions_handlers.INotificationWindowController.unlock (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController — DECLARES_PROPERTY → notification.actions_handlers.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- notification.actions_handlers.INotificationWindowController — DECLARES_PROPERTY → notification.actions_handlers.INotificationWindowController.postponedCount (Runtime property descriptor)
- notification.actions_handlers.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getClientShields (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getCompensation (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getDivision (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getDivisions (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isUnset (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isYearGap (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.runQuests (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — DECLARES_METHOD → notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_METHOD → notification.actions_handlers.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.config (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — DECLARES_PROPERTY → notification.actions_handlers.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IWGNPSteamAccRequestController — DECLARES_METHOD → notification.actions_handlers.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- notification.actions_handlers.IWGNPSteamAccRequestController — DECLARES_METHOD → notification.actions_handlers.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- notification.actions_handlers.IWGNPSteamAccRequestController — DECLARES_METHOD → notification.actions_handlers.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- notification.actions_handlers.IWGNPSteamAccRequestController — DECLARES_PROPERTY → notification.actions_handlers.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- notification.actions_handlers.IWGNPSteamAccRequestController — DECLARES_PROPERTY → notification.actions_handlers.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- notification.actions_handlers.IWGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.addListener (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.changeState (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.fini (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getAccessTokenData (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getAccountProfile (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getClanCommonData (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getClanDbID (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getClanDossier (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getLimits (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getStateID (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.getWebRequester (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.init (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.invalidate (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.isAvailable (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.isLoggedOn (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.login (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.onStateUpdated (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.removeListener (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.requestUsers (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.resyncLogin (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.sendRequest (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.start (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.stop (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_METHOD → notification.actions_handlers.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- notification.actions_handlers.IWebController — DECLARES_PROPERTY → notification.actions_handlers.IWebController.isStarted (Runtime property descriptor)
- notification.actions_handlers.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.getQuestIdx (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.getQuestType (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isFinished (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isModeAvailable (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isPromoEnabled (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.isWinbackQuest (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_METHOD → notification.actions_handlers.IWinbackController.parseOfferToken (Runtime class dictionary)
- notification.actions_handlers.IWinbackController — DECLARES_PROPERTY → notification.actions_handlers.IWinbackController.winbackConfig (Runtime property descriptor)
- notification.actions_handlers.IWinbackController — DECLARES_PROPERTY → notification.actions_handlers.IWinbackController.winbackPromoURL (Runtime property descriptor)
- notification.actions_handlers.IWinbackController — DECLARES_PROPERTY → notification.actions_handlers.IWinbackController.winbackQuests (Runtime property descriptor)
- notification.actions_handlers.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_PROPERTY → notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- notification.actions_handlers.NavigationDisabledActionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.NotificationPriorityLevel — DECLARES_METHOD → notification.actions_handlers.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.actions_handlers.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.NotificationsActionsHandlers — DECLARES_METHOD → notification.actions_handlers.NotificationsActionsHandlers.cleanUp (Runtime class dictionary)
- notification.actions_handlers.NotificationsActionsHandlers — DECLARES_METHOD → notification.actions_handlers.NotificationsActionsHandlers.handleAction (Runtime class dictionary)
- notification.actions_handlers.NotificationsActionsHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.OpenCustomizationHandler — DECLARES_METHOD → notification.actions_handlers.OpenCustomizationHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.OpenCustomizationHandler — DECLARES_METHOD → notification.actions_handlers.OpenCustomizationHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.OpenCustomizationHandler — DECLARES_METHOD → notification.actions_handlers.OpenCustomizationHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.OpenCustomizationHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.OpenPersonalMissionHandler — DECLARES_METHOD → notification.actions_handlers.OpenPersonalMissionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.OpenPersonalMissionHandler — DECLARES_METHOD → notification.actions_handlers.OpenPersonalMissionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.OpenPersonalMissionHandler — DECLARES_METHOD → notification.actions_handlers.OpenPersonalMissionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.OpenPersonalMissionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.OpenPollHandler — DECLARES_METHOD → notification.actions_handlers.OpenPollHandler._OpenPollHandler__doOpen (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler — DECLARES_METHOD → notification.actions_handlers.OpenPollHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler — DECLARES_METHOD → notification.actions_handlers.OpenPollHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler — DECLARES_METHOD → notification.actions_handlers.OpenPollHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.PENALTY_TYPES — INHERITS → enum.Enum (Runtime class __bases__)
- notification.actions_handlers.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ProlongStyleRent — DECLARES_METHOD → notification.actions_handlers.ProlongStyleRent.getActions (Runtime class dictionary)
- notification.actions_handlers.ProlongStyleRent — DECLARES_METHOD → notification.actions_handlers.ProlongStyleRent.getNotType (Runtime class dictionary)
- notification.actions_handlers.ProlongStyleRent — DECLARES_METHOD → notification.actions_handlers.ProlongStyleRent.handleAction (Runtime class dictionary)
- notification.actions_handlers.ProlongStyleRent — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.RequestResultsContext — DECLARES_METHOD → notification.actions_handlers.RequestResultsContext.getArenaBonusType (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext — DECLARES_METHOD → notification.actions_handlers.RequestResultsContext.getArenaUniqueID (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext — DECLARES_METHOD → notification.actions_handlers.RequestResultsContext.needToShowIfPosted (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext — DECLARES_METHOD → notification.actions_handlers.RequestResultsContext.needToShowImmediately (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext — DECLARES_METHOD → notification.actions_handlers.RequestResultsContext.resetCache (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.SFViewLoadParams — DECLARES_PROPERTY → notification.actions_handlers.SFViewLoadParams.uiImpl (Runtime property descriptor)
- notification.actions_handlers.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- notification.actions_handlers.SecurityLinkHandler — DECLARES_METHOD → notification.actions_handlers.SecurityLinkHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.SecurityLinkHandler — DECLARES_METHOD → notification.actions_handlers.SecurityLinkHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.SecurityLinkHandler — DECLARES_METHOD → notification.actions_handlers.SecurityLinkHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.SecurityLinkHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.SelectBattleRoyaleMode — DECLARES_METHOD → notification.actions_handlers.SelectBattleRoyaleMode.getActions (Runtime class dictionary)
- notification.actions_handlers.SelectBattleRoyaleMode — DECLARES_METHOD → notification.actions_handlers.SelectBattleRoyaleMode.getNotType (Runtime class dictionary)
- notification.actions_handlers.SelectBattleRoyaleMode — DECLARES_METHOD → notification.actions_handlers.SelectBattleRoyaleMode.handleAction (Runtime class dictionary)
- notification.actions_handlers.SelectBattleRoyaleMode — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowBattleResultsHandler._canNavigate (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowBattleResultsHandler._showWindow (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowBattleResultsHandler._updateNotification (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowBattleResultsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler — INHERITS → notification.actions_handlers._ShowArenaResultHandler (Runtime class __bases__)
- notification.actions_handlers.ShowFortBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowFortBattleResultsHandler._showWindow (Runtime class dictionary)
- notification.actions_handlers.ShowFortBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowFortBattleResultsHandler._updateNotification (Runtime class dictionary)
- notification.actions_handlers.ShowFortBattleResultsHandler — DECLARES_METHOD → notification.actions_handlers.ShowFortBattleResultsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowFortBattleResultsHandler — INHERITS → notification.actions_handlers._ShowArenaResultHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedBattlePageHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedBattlePageHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedBattlePageHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedBattlePageHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowRankedBattlePageHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedBattlePageHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedBattlePageHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedFinalYearHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedFinalYearHandler._ShowRankedFinalYearHandler__showFinalAward (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedFinalYearHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedFinalYearHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedFinalYearHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedSeasonCompleteHandler._ShowRankedSeasonCompleteHandler__showSeasonAward (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedSeasonCompleteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedSeasonCompleteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedSeasonCompleteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedYearPositionHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedYearPositionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedYearPositionHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedYearPositionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowRankedYearPositionHandler — DECLARES_METHOD → notification.actions_handlers.ShowRankedYearPositionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedYearPositionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- notification.actions_handlers.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- notification.actions_handlers.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- notification.actions_handlers.VehicleSelectionNotificationLogger — DECLARES_METHOD → notification.actions_handlers.VehicleSelectionNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.actions_handlers.VehicleSelectionNotificationLogger — DECLARES_METHOD → notification.actions_handlers.VehicleSelectionNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.actions_handlers.VehicleSelectionNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.actions_handlers.ViewID — INHERITS → __builtin__.str (Runtime class __bases__)
- notification.actions_handlers.ViewID — INHERITS → enum.Enum (Runtime class __bases__)
- notification.actions_handlers.WGNCActionsHandler — DECLARES_METHOD → notification.actions_handlers.WGNCActionsHandler._WGNCActionsHandler__showMessage (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler — DECLARES_METHOD → notification.actions_handlers.WGNCActionsHandler._canNavigate (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler — DECLARES_METHOD → notification.actions_handlers.WGNCActionsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler — DECLARES_METHOD → notification.actions_handlers.WGNCActionsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler — DECLARES_PROPERTY → notification.actions_handlers.WGNCActionsHandler.prbDispatcher (Runtime property descriptor)
- notification.actions_handlers.WGNCActionsHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._AcceptClanAppHandler — DECLARES_METHOD → notification.actions_handlers._AcceptClanAppHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._AcceptClanAppHandler — DECLARES_METHOD → notification.actions_handlers._AcceptClanAppHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._AcceptClanAppHandler — DECLARES_METHOD → notification.actions_handlers._AcceptClanAppHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._AcceptClanAppHandler — INHERITS → notification.actions_handlers._ClanAppHandler (Runtime class __bases__)
- notification.actions_handlers._AcceptClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._AcceptClanInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._AcceptClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._AcceptClanInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._AcceptClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._AcceptClanInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._AcceptClanInviteHandler — INHERITS → notification.actions_handlers._ClanInviteHandler (Runtime class __bases__)
- notification.actions_handlers._AffirmativePM3Notification — DECLARES_METHOD → notification.actions_handlers._AffirmativePM3Notification.doAction (Runtime class dictionary)
- notification.actions_handlers._AffirmativePM3Notification — DECLARES_METHOD → notification.actions_handlers._AffirmativePM3Notification.getActions (Runtime class dictionary)
- notification.actions_handlers._AffirmativePM3Notification — DECLARES_METHOD → notification.actions_handlers._AffirmativePM3Notification.getNotType (Runtime class dictionary)
- notification.actions_handlers._AffirmativePM3Notification — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._BattleMattersTaskReminder — DECLARES_METHOD → notification.actions_handlers._BattleMattersTaskReminder.doAction (Runtime class dictionary)
- notification.actions_handlers._BattleMattersTaskReminder — DECLARES_METHOD → notification.actions_handlers._BattleMattersTaskReminder.getActions (Runtime class dictionary)
- notification.actions_handlers._BattleMattersTaskReminder — DECLARES_METHOD → notification.actions_handlers._BattleMattersTaskReminder.getNotType (Runtime class dictionary)
- notification.actions_handlers._BattleMattersTaskReminder — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ChallengesReminderNotification — DECLARES_METHOD → notification.actions_handlers._ChallengesReminderNotification.doAction (Runtime class dictionary)
- notification.actions_handlers._ChallengesReminderNotification — DECLARES_METHOD → notification.actions_handlers._ChallengesReminderNotification.getActions (Runtime class dictionary)
- notification.actions_handlers._ChallengesReminderNotification — DECLARES_METHOD → notification.actions_handlers._ChallengesReminderNotification.getNotType (Runtime class dictionary)
- notification.actions_handlers._ChallengesReminderNotification — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ClaimRewardPostProgression — DECLARES_METHOD → notification.actions_handlers._ClaimRewardPostProgression.doAction (Runtime class dictionary)
- notification.actions_handlers._ClaimRewardPostProgression — DECLARES_METHOD → notification.actions_handlers._ClaimRewardPostProgression.getActions (Runtime class dictionary)
- notification.actions_handlers._ClaimRewardPostProgression — DECLARES_METHOD → notification.actions_handlers._ClaimRewardPostProgression.getNotType (Runtime class dictionary)
- notification.actions_handlers._ClaimRewardPostProgression — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ClanAppHandler — DECLARES_METHOD → notification.actions_handlers._ClanAppHandler._getAccountID (Runtime class dictionary)
- notification.actions_handlers._ClanAppHandler — DECLARES_METHOD → notification.actions_handlers._ClanAppHandler._getApplicationID (Runtime class dictionary)
- notification.actions_handlers._ClanAppHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._ClanInviteHandler._getInviteID (Runtime class dictionary)
- notification.actions_handlers._ClanInviteHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._DeclineClanAppHandler — DECLARES_METHOD → notification.actions_handlers._DeclineClanAppHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._DeclineClanAppHandler — DECLARES_METHOD → notification.actions_handlers._DeclineClanAppHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._DeclineClanAppHandler — DECLARES_METHOD → notification.actions_handlers._DeclineClanAppHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._DeclineClanAppHandler — INHERITS → notification.actions_handlers._ClanAppHandler (Runtime class __bases__)
- notification.actions_handlers._DeclineClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._DeclineClanInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._DeclineClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._DeclineClanInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._DeclineClanInviteHandler — DECLARES_METHOD → notification.actions_handlers._DeclineClanInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._DeclineClanInviteHandler — INHERITS → notification.actions_handlers._ClanInviteHandler (Runtime class __bases__)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler — DECLARES_METHOD → notification.actions_handlers._LootBoxSystemAutoOpenHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler — DECLARES_METHOD → notification.actions_handlers._LootBoxSystemAutoOpenHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler — DECLARES_METHOD → notification.actions_handlers._LootBoxSystemAutoOpenHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._LootBoxesAutoOpenHandler — DECLARES_METHOD → notification.actions_handlers._LootBoxesAutoOpenHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._LootBoxesAutoOpenHandler — DECLARES_METHOD → notification.actions_handlers._LootBoxesAutoOpenHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._LootBoxesAutoOpenHandler — DECLARES_METHOD → notification.actions_handlers._LootBoxesAutoOpenHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._LootBoxesAutoOpenHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenAchievementsScreen — DECLARES_METHOD → notification.actions_handlers._OpenAchievementsScreen.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenAchievementsScreen — DECLARES_METHOD → notification.actions_handlers._OpenAchievementsScreen.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenAchievementsScreen — DECLARES_METHOD → notification.actions_handlers._OpenAchievementsScreen.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenAchievementsScreen — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenAdvancedAchievementsScreen — DECLARES_METHOD → notification.actions_handlers._OpenAdvancedAchievementsScreen.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenAdvancedAchievementsScreen — DECLARES_METHOD → notification.actions_handlers._OpenAdvancedAchievementsScreen.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenAdvancedAchievementsScreen — DECLARES_METHOD → notification.actions_handlers._OpenAdvancedAchievementsScreen.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenAdvancedAchievementsScreen — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBPExtraWillEndSoon — DECLARES_METHOD → notification.actions_handlers._OpenBPExtraWillEndSoon.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBPExtraWillEndSoon — DECLARES_METHOD → notification.actions_handlers._OpenBPExtraWillEndSoon.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBPExtraWillEndSoon — DECLARES_METHOD → notification.actions_handlers._OpenBPExtraWillEndSoon.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBPExtraWillEndSoon — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBarracksHandler — DECLARES_METHOD → notification.actions_handlers._OpenBarracksHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBarracksHandler — DECLARES_METHOD → notification.actions_handlers._OpenBarracksHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBarracksHandler — DECLARES_METHOD → notification.actions_handlers._OpenBarracksHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBarracksHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBattlePassChapterChoiceView — DECLARES_METHOD → notification.actions_handlers._OpenBattlePassChapterChoiceView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassChapterChoiceView — DECLARES_METHOD → notification.actions_handlers._OpenBattlePassChapterChoiceView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassChapterChoiceView — DECLARES_METHOD → notification.actions_handlers._OpenBattlePassChapterChoiceView.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassChapterChoiceView — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBattlePassProgressionView — DECLARES_METHOD → notification.actions_handlers._OpenBattlePassProgressionView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassProgressionView — DECLARES_METHOD → notification.actions_handlers._OpenBattlePassProgressionView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassProgressionView — DECLARES_METHOD → notification.actions_handlers._OpenBattlePassProgressionView.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassProgressionView — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenChapterChoiceView — DECLARES_METHOD → notification.actions_handlers._OpenChapterChoiceView.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenChapterChoiceView — INHERITS → notification.actions_handlers._OpenBattlePassProgressionView (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionEntryHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionEntryHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionEntryHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionEntryHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionEntryHandler — INHERITS → notification.actions_handlers._OpenCollectionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionRenewHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionRenewHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRenewHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionRenewHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRenewHandler — INHERITS → notification.actions_handlers._OpenCollectionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionRewardHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionRewardHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRewardHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionRewardHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRewardHandler — DECLARES_METHOD → notification.actions_handlers._OpenCollectionRewardHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRewardHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenConfirmEmailHandler — DECLARES_METHOD → notification.actions_handlers._OpenConfirmEmailHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenConfirmEmailHandler — DECLARES_METHOD → notification.actions_handlers._OpenConfirmEmailHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenConfirmEmailHandler — DECLARES_METHOD → notification.actions_handlers._OpenConfirmEmailHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenConfirmEmailHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCrewPostProgression — DECLARES_METHOD → notification.actions_handlers._OpenCrewPostProgression.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCrewPostProgression — DECLARES_METHOD → notification.actions_handlers._OpenCrewPostProgression.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCrewPostProgression — DECLARES_METHOD → notification.actions_handlers._OpenCrewPostProgression.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCrewPostProgression — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCustomizationStylesSection — DECLARES_METHOD → notification.actions_handlers._OpenCustomizationStylesSection.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCustomizationStylesSection — DECLARES_METHOD → notification.actions_handlers._OpenCustomizationStylesSection.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCustomizationStylesSection — DECLARES_METHOD → notification.actions_handlers._OpenCustomizationStylesSection.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCustomizationStylesSection — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenDelayedReward — DECLARES_METHOD → notification.actions_handlers._OpenDelayedReward.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenDelayedReward — DECLARES_METHOD → notification.actions_handlers._OpenDelayedReward.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenDelayedReward — DECLARES_METHOD → notification.actions_handlers._OpenDelayedReward.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenDelayedReward — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow — DECLARES_METHOD → notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow — DECLARES_METHOD → notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow — DECLARES_METHOD → notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenEventBoardsHandler — DECLARES_METHOD → notification.actions_handlers._OpenEventBoardsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenEventBoardsHandler — DECLARES_METHOD → notification.actions_handlers._OpenEventBoardsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenEventBoardsHandler — DECLARES_METHOD → notification.actions_handlers._OpenEventBoardsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._OpenEventBoardsHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenGoldExchangeWindow — DECLARES_METHOD → notification.actions_handlers._OpenGoldExchangeWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenGoldExchangeWindow — DECLARES_METHOD → notification.actions_handlers._OpenGoldExchangeWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenGoldExchangeWindow — DECLARES_METHOD → notification.actions_handlers._OpenGoldExchangeWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenGoldExchangeWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenIntegratedAuctionFinish — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuctionFinish.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionFinish — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuctionFinish.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionFinish — INHERITS → notification.actions_handlers._OpenIntegratedAuction (Runtime class __bases__)
- notification.actions_handlers._OpenIntegratedAuctionStart — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuctionStart.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionStart — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuctionStart.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionStart — INHERITS → notification.actions_handlers._OpenIntegratedAuction (Runtime class __bases__)
- notification.actions_handlers._OpenIntegratedAuction — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuction.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuction — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuction.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuction — DECLARES_METHOD → notification.actions_handlers._OpenIntegratedAuction.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuction — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenLootBoxSystemHandler — DECLARES_METHOD → notification.actions_handlers._OpenLootBoxSystemHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxSystemHandler — DECLARES_METHOD → notification.actions_handlers._OpenLootBoxSystemHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxSystemHandler — DECLARES_METHOD → notification.actions_handlers._OpenLootBoxSystemHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxSystemHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenLootBoxesHandler — DECLARES_METHOD → notification.actions_handlers._OpenLootBoxesHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxesHandler — DECLARES_METHOD → notification.actions_handlers._OpenLootBoxesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxesHandler — DECLARES_METHOD → notification.actions_handlers._OpenLootBoxesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxesHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenMapboxProgression — DECLARES_METHOD → notification.actions_handlers._OpenMapboxProgression.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxProgression — DECLARES_METHOD → notification.actions_handlers._OpenMapboxProgression.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxProgression — DECLARES_METHOD → notification.actions_handlers._OpenMapboxProgression.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxProgression — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenMapboxSurvey — DECLARES_METHOD → notification.actions_handlers._OpenMapboxSurvey.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxSurvey — DECLARES_METHOD → notification.actions_handlers._OpenMapboxSurvey.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxSurvey — DECLARES_METHOD → notification.actions_handlers._OpenMapboxSurvey.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxSurvey — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenMissingEventsHandler — DECLARES_METHOD → notification.actions_handlers._OpenMissingEventsHandler._OpenMissingEventsHandler__showErrorMessage (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler — DECLARES_METHOD → notification.actions_handlers._OpenMissingEventsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler — DECLARES_METHOD → notification.actions_handlers._OpenMissingEventsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler — DECLARES_METHOD → notification.actions_handlers._OpenMissingEventsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenNotrecruitedHandler — DECLARES_METHOD → notification.actions_handlers._OpenNotrecruitedHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedHandler — DECLARES_METHOD → notification.actions_handlers._OpenNotrecruitedHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedHandler — DECLARES_METHOD → notification.actions_handlers._OpenNotrecruitedHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenNotrecruitedSysMessageHandler — DECLARES_METHOD → notification.actions_handlers._OpenNotrecruitedSysMessageHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedSysMessageHandler — INHERITS → notification.actions_handlers._OpenNotrecruitedHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPM3Operation — DECLARES_METHOD → notification.actions_handlers._OpenPM3Operation.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPM3Operation — DECLARES_METHOD → notification.actions_handlers._OpenPM3Operation.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPM3Operation — DECLARES_METHOD → notification.actions_handlers._OpenPM3Operation.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPM3Operation — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPersonalReservesHandler — DECLARES_METHOD → notification.actions_handlers._OpenPersonalReservesHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPersonalReservesHandler — DECLARES_METHOD → notification.actions_handlers._OpenPersonalReservesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPersonalReservesHandler — DECLARES_METHOD → notification.actions_handlers._OpenPersonalReservesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPersonalReservesHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPrestigeOnboardingWindow — DECLARES_METHOD → notification.actions_handlers._OpenPrestigeOnboardingWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeOnboardingWindow — DECLARES_METHOD → notification.actions_handlers._OpenPrestigeOnboardingWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeOnboardingWindow — DECLARES_METHOD → notification.actions_handlers._OpenPrestigeOnboardingWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeOnboardingWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPrestigeVehicleStats — DECLARES_METHOD → notification.actions_handlers._OpenPrestigeVehicleStats.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeVehicleStats — DECLARES_METHOD → notification.actions_handlers._OpenPrestigeVehicleStats.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeVehicleStats — DECLARES_METHOD → notification.actions_handlers._OpenPrestigeVehicleStats.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeVehicleStats — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenProgressiveRewardView — DECLARES_METHOD → notification.actions_handlers._OpenProgressiveRewardView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenProgressiveRewardView — DECLARES_METHOD → notification.actions_handlers._OpenProgressiveRewardView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenProgressiveRewardView — DECLARES_METHOD → notification.actions_handlers._OpenProgressiveRewardView.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenProgressiveRewardView — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPunishmentWindowHandler — DECLARES_METHOD → notification.actions_handlers._OpenPunishmentWindowHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPunishmentWindowHandler — DECLARES_METHOD → notification.actions_handlers._OpenPunishmentWindowHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPunishmentWindowHandler — DECLARES_METHOD → notification.actions_handlers._OpenPunishmentWindowHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._OpenPunishmentWindowHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection — DECLARES_METHOD → notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection — DECLARES_METHOD → notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection — DECLARES_METHOD → notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest — DECLARES_METHOD → notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest — INHERITS → notification.actions_handlers._OpenWinbackSelectableRewardView (Runtime class __bases__)
- notification.actions_handlers._OpenWinbackSelectableRewardView — DECLARES_METHOD → notification.actions_handlers._OpenWinbackSelectableRewardView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardView — DECLARES_METHOD → notification.actions_handlers._OpenWinbackSelectableRewardView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardView — DECLARES_METHOD → notification.actions_handlers._OpenWinbackSelectableRewardView.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardView — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenXpExchangeWindow — DECLARES_METHOD → notification.actions_handlers._OpenXpExchangeWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenXpExchangeWindow — DECLARES_METHOD → notification.actions_handlers._OpenXpExchangeWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenXpExchangeWindow — DECLARES_METHOD → notification.actions_handlers._OpenXpExchangeWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenXpExchangeWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpentBlueprintsConvertSale — DECLARES_METHOD → notification.actions_handlers._OpentBlueprintsConvertSale.doAction (Runtime class dictionary)
- notification.actions_handlers._OpentBlueprintsConvertSale — DECLARES_METHOD → notification.actions_handlers._OpentBlueprintsConvertSale.getActions (Runtime class dictionary)
- notification.actions_handlers._OpentBlueprintsConvertSale — DECLARES_METHOD → notification.actions_handlers._OpentBlueprintsConvertSale.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpentBlueprintsConvertSale — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._PetSystemPetAddedNotification — DECLARES_METHOD → notification.actions_handlers._PetSystemPetAddedNotification.doAction (Runtime class dictionary)
- notification.actions_handlers._PetSystemPetAddedNotification — DECLARES_METHOD → notification.actions_handlers._PetSystemPetAddedNotification.getActions (Runtime class dictionary)
- notification.actions_handlers._PetSystemPetAddedNotification — DECLARES_METHOD → notification.actions_handlers._PetSystemPetAddedNotification.getNotType (Runtime class dictionary)
- notification.actions_handlers._PetSystemPetAddedNotification — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowArenaResultHandler — DECLARES_METHOD → notification.actions_handlers._ShowArenaResultHandler._showI18nMessage (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler — DECLARES_METHOD → notification.actions_handlers._ShowArenaResultHandler._showWindow (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler — DECLARES_METHOD → notification.actions_handlers._ShowArenaResultHandler._updateNotification (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler — DECLARES_METHOD → notification.actions_handlers._ShowArenaResultHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler — DECLARES_METHOD → notification.actions_handlers._ShowArenaResultHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanAppUserInfoHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanAppUserInfoHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppUserInfoHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanAppUserInfoHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppUserInfoHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanAppUserInfoHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppUserInfoHandler — INHERITS → notification.actions_handlers._ClanAppHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanAppsHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanAppsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppsHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanAppsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppsHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanAppsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppsHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanInvitesHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanInvitesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanInvitesHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanInvitesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanInvitesHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanInvitesHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanInvitesHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanProfileHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanProfileHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanProfileHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanProfileHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanProfileHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanProfileHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanProfileHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanSettingsFromAppsHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanSettingsFromAppsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsFromAppsHandler — INHERITS → notification.actions_handlers._ShowClanSettingsHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanSettingsFromInvitesHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanSettingsFromInvitesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsFromInvitesHandler — INHERITS → notification.actions_handlers._ShowClanSettingsHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanSettingsHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanSettingsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsHandler — DECLARES_METHOD → notification.actions_handlers._ShowClanSettingsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._WotPlusExpiredNotification — DECLARES_METHOD → notification.actions_handlers._WotPlusExpiredNotification.doAction (Runtime class dictionary)
- notification.actions_handlers._WotPlusExpiredNotification — DECLARES_METHOD → notification.actions_handlers._WotPlusExpiredNotification.getActions (Runtime class dictionary)
- notification.actions_handlers._WotPlusExpiredNotification — DECLARES_METHOD → notification.actions_handlers._WotPlusExpiredNotification.getNotType (Runtime class dictionary)
- notification.actions_handlers._WotPlusExpiredNotification — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- notification.actions_handlers.long — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- notification.actions_handlers.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- notification.actions_handlers.proto_getter — DECLARES_METHOD → notification.actions_handlers.proto_getter.get (Runtime class dictionary)
- notification.actions_handlers.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.actions_handlers — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- notification.actions_handlers — EXPOSES_RUNTIME_INSTANCE → gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- notification.actions_handlers — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- notification.actions_handlers — IMPORTS → BigWorld (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.shared.actions (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.shared.events (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → gui.wgcg.clan.contexts (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- notification.actions_handlers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:42Z | runtime_introspection | Read-only REPL inventory: 972 symbols and 934 relationships.
