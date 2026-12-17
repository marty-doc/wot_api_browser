# notification.actions_handlers runtime API

- Module: notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:29Z
- Symbols: 972
- Resources: 0

## Runtime symbols

### notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 202, 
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
  "attribute_count": 6, 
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
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.AcceptPrbInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.AcceptPrbInviteHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AcceptPrbInviteHandler", 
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
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.ActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ActionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ActionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.AdvancedAchievementButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 8, 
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
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.AdvancedAchievementLogger.logCardClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.AdvancedAchievementLogger.logCategoryClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.AdvancedAchievementLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.AdvancedAchievementLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.AdvancedAchievementViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.ApproveFriendshipHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ApproveFriendshipHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ApproveFriendshipHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ApproveFriendshipHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ApproveFriendshipHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.BARRACKS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.CancelFriendshipHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.CancelFriendshipHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.CancelFriendshipHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.CancelFriendshipHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.CancelFriendshipHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ClaimRewardForPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.ClaimRewardForPostProgression", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ClaimRewardForPostProgression._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClaimRewardForPostProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ClaimRewardForPostProgression._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClaimRewardForPostProgression", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ClanRulesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.ClanRulesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ClanRulesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClanRulesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ClanRulesHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ClanRulesHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.CustomizationModeSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 8, 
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
  "attribute_count": 21, 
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
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.DeclinePrbInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.DeclinePrbInviteHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 7, 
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
  "attribute_count": 9, 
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
  "attribute_count": 45, 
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

### notification.actions_handlers.HangarSoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.HangarSoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.HangarSoundWebApi.hangarSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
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
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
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
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### notification.actions_handlers.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "notification.actions_handlers.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController", 
  "signature_details": {
    "arg_count": 17, 
    "argument_names": [
      "self", 
      "url", 
      "title", 
      "showActionBtn", 
      "showWaiting", 
      "browserID", 
      "isAsync", 
      "browserSize", 
      "isDefault", 
      "callback", 
      "showCloseBtn", 
      "useBrowserWindow", 
      "isModal", 
      "showCreateWaiting", 
      "handlers", 
      "showBrowserCallback", 
      "isSolidBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "True", 
      "", 
      "False", 
      "", 
      "True", 
      "", 
      "False", 
      "True", 
      "False", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 21, 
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
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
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
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### notification.actions_handlers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILobbyContext", 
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

### notification.actions_handlers.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 12, 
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
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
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
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 40, 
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
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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
  "owner_class": "notification.actions_handlers.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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
  "attribute_count": 27, 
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
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 45, 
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
    "LOOTBOX_SYSTEM_START", 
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
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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
  "owner_class": "notification.actions_handlers.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.NotificationsActionsHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.NotificationsActionsHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.NotificationsActionsHandlers.handleAction

- Kind: method
- Signature: (self, model, typeID, entityID, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.NotificationsActionsHandlers", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "typeID", 
      "entityID", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenCustomizationHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenCustomizationHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenCustomizationHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenPersonalMissionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenPersonalMissionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenPersonalMissionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenPollHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers.OpenPollHandler", 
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

### notification.actions_handlers.OpenPollHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenPollHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.OpenPollHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.OpenPollHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.PENALTY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 42, 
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
  "attribute_count": 4, 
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
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.ProlongStyleRent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ProlongStyleRent.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ProlongStyleRent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ProlongStyleRent.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ProlongStyleRent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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
  "attribute_count": 10, 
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
  "owner_class": "notification.actions_handlers.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.RequestResultsContext.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.RequestResultsContext.needToShowIfPosted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.RequestResultsContext.needToShowImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.RequestResultsContext.resetCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.RequestResultsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.SecurityLinkHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SecurityLinkHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SecurityLinkHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SecurityLinkHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SecurityLinkHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SelectBattleRoyaleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SelectBattleRoyaleMode.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SelectBattleRoyaleMode.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowBattleResultsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowBattleResultsHandler._showWindow

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.ShowBattleResultsHandler._updateNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowBattleResultsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowBattleResultsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowFortBattleResultsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.ShowFortBattleResultsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notification", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowFortBattleResultsHandler._updateNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowFortBattleResultsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowFortBattleResultsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowFortBattleResultsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedBattlePageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedBattlePageHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedBattlePageHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedFinalYearHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedFinalYearHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedFinalYearHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedFinalYearHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedFinalYearHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quest", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedSeasonCompleteHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedSeasonCompleteHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedYearPositionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers.ShowRankedYearPositionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedYearPositionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedYearPositionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.ShowRankedYearPositionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.ShowRankedYearPositionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 10, 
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
  "attribute_count": 232, 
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
  "attribute_count": 2, 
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
  "owner_class": "notification.actions_handlers.VehicleSelectionNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.VehicleSelectionNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.VehicleSelectionNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.ViewID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers.WGNCActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.WGNCActionsHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.WGNCActionsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.WGNCActionsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._AcceptClanAppHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._AcceptClanAppHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanAppHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._AcceptClanAppHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanAppHandler", 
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

### notification.actions_handlers._AcceptClanInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._AcceptClanInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._AcceptClanInviteHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler", 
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

### notification.actions_handlers._AffirmativePM3Notification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._AffirmativePM3Notification", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._AffirmativePM3Notification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AffirmativePM3Notification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._AffirmativePM3Notification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._AffirmativePM3Notification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._BattleMattersTaskReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._BattleMattersTaskReminder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._BattleMattersTaskReminder.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._BattleMattersTaskReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._BattleMattersTaskReminder.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._BattleMattersTaskReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ChallengesReminderNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._ChallengesReminderNotification", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ChallengesReminderNotification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ChallengesReminderNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ChallengesReminderNotification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ChallengesReminderNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ClaimRewardPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._ClaimRewardPostProgression", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers._ClaimRewardPostProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClaimRewardPostProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ClaimRewardPostProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClaimRewardPostProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ClanAppHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._ClanAppHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ClanAppHandler._getApplicationID

- Kind: method
- Signature: (self, model, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ClanAppHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ClanInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "notification.actions_handlers._ClanInviteHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._DeclineClanAppHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._DeclineClanAppHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._DeclineClanAppHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler", 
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

### notification.actions_handlers._DeclineClanInviteHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._DeclineClanInviteHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._DeclineClanInviteHandler.handleAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler", 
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

### notification.actions_handlers._LootBoxSystemAutoOpenHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._LootBoxSystemAutoOpenHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._LootBoxSystemAutoOpenHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxSystemAutoOpenHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._LootBoxSystemAutoOpenHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxSystemAutoOpenHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._LootBoxesAutoOpenHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._LootBoxesAutoOpenHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._LootBoxesAutoOpenHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenAchievementsScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenAchievementsScreen", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenAchievementsScreen.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAchievementsScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenAchievementsScreen.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAchievementsScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenAdvancedAchievementsScreen", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAdvancedAchievementsScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenAdvancedAchievementsScreen.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenAdvancedAchievementsScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBPExtraWillEndSoon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenBPExtraWillEndSoon", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBPExtraWillEndSoon.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBPExtraWillEndSoon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBPExtraWillEndSoon.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBPExtraWillEndSoon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBarracksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenBarracksHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBarracksHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBarracksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBarracksHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBarracksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBattlePassChapterChoiceView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBattlePassProgressionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBattlePassProgressionView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenBattlePassProgressionView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenChapterChoiceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "notification.actions_handlers._OpenChapterChoiceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionEntryHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenCollectionEntryHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionEntryHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionEntryHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenCollectionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionRenewHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenCollectionRenewHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionRenewHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRenewHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionRewardHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionRewardHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCollectionRewardHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenConfirmEmailHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenConfirmEmailHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers._OpenConfirmEmailHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenConfirmEmailHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenConfirmEmailHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenConfirmEmailHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCrewPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenCrewPostProgression", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCrewPostProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCrewPostProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCrewPostProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCrewPostProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCustomizationStylesSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers._OpenCustomizationStylesSection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCustomizationStylesSection.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCustomizationStylesSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenCustomizationStylesSection.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenCustomizationStylesSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenDelayedReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenDelayedReward", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenDelayedReward.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenDelayedReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenDelayedReward.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenDelayedReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenEpicBattlesAfterBattleWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEpicBattlesAfterBattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEpicBattlesAfterBattleWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenEventBoardsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenEventBoardsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenEventBoardsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEventBoardsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenEventBoardsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenEventBoardsHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenGoldExchangeWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenGoldExchangeWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenGoldExchangeWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenIntegratedAuction", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuction.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuction.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuctionFinish

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionFinish", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuctionFinish.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionFinish", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuctionStart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionStart", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenIntegratedAuctionStart.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionStart", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenLootBoxSystemHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenLootBoxSystemHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenLootBoxSystemHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenLootBoxesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenLootBoxesHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenLootBoxesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMapboxProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenMapboxProgression", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMapboxProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMapboxProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMapboxSurvey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenMapboxSurvey", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMapboxSurvey.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxSurvey", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMapboxSurvey.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMapboxSurvey", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMissingEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMissingEventsHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMissingEventsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenMissingEventsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenMissingEventsHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenNotrecruitedHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenNotrecruitedHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenNotrecruitedHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenNotrecruitedHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenNotrecruitedHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenNotrecruitedHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenNotrecruitedSysMessageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "notification.actions_handlers._OpenNotrecruitedSysMessageHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPM3Operation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenPM3Operation", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPM3Operation.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPM3Operation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPM3Operation.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPM3Operation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPersonalReservesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPersonalReservesHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPersonalReservesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenPrestigeOnboardingWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeOnboardingWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPrestigeOnboardingWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeOnboardingWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPrestigeVehicleStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "notification.actions_handlers._OpenPrestigeVehicleStats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPrestigeVehicleStats.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPrestigeVehicleStats.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPrestigeVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenProgressiveRewardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenProgressiveRewardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenProgressiveRewardView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenProgressiveRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenProgressiveRewardView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenProgressiveRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPunishmentWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPunishmentWindowHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenPunishmentWindowHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenPunishmentWindowHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "notification.actions_handlers._OpenSeniorityAwardsVehicleSelection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenSeniorityAwardsVehicleSelection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenSeniorityAwardsVehicleSelection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenWinbackSelectableRewardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenWinbackSelectableRewardView.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenWinbackSelectableRewardView.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenXpExchangeWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpenXpExchangeWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenXpExchangeWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenXpExchangeWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpenXpExchangeWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpenXpExchangeWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpentBlueprintsConvertSale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._OpentBlueprintsConvertSale", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpentBlueprintsConvertSale.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpentBlueprintsConvertSale", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._OpentBlueprintsConvertSale.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._OpentBlueprintsConvertSale", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._PetSystemPetAddedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._PetSystemPetAddedNotification", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._PetSystemPetAddedNotification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._PetSystemPetAddedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._PetSystemPetAddedNotification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._PetSystemPetAddedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowArenaResultHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "msgType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowArenaResultHandler._showWindow

- Kind: method
- Signature: (self, notification, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notification", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowArenaResultHandler._updateNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowArenaResultHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowArenaResultHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanAppUserInfoHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._ShowClanAppUserInfoHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanAppUserInfoHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppUserInfoHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanAppUserInfoHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppUserInfoHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanAppsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._ShowClanAppsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanAppsHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanAppsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanAppsHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanInvitesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._ShowClanInvitesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanInvitesHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanInvitesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanInvitesHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanInvitesHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanProfileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._ShowClanProfileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanProfileHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanProfileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanProfileHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanProfileHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanSettingsFromAppsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "notification.actions_handlers._ShowClanSettingsFromAppsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanSettingsFromInvitesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "notification.actions_handlers._ShowClanSettingsFromInvitesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanSettingsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "notification.actions_handlers._ShowClanSettingsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._ShowClanSettingsHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._ShowClanSettingsHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._WotPlusExpiredNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "notification.actions_handlers._WotPlusExpiredNotification", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._WotPlusExpiredNotification.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._WotPlusExpiredNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers._WotPlusExpiredNotification.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.actions_handlers._WotPlusExpiredNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.adisp_process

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

### notification.actions_handlers.collectAllNotificationsActionsHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.createAdvancedAchievementsCatalogInitAchievementIDs

- Kind: function
- Signature: (achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.crewBooksViewedCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/crew_books_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 2, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.getWotPlusShopUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.hideWebBrowserOverlay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.isExtraChapterSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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

### notification.actions_handlers.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 0, 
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
  "attribute_count": 1, 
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
  "owner_class": "notification.actions_handlers.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handlersClasses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showAcceptClanInviteDialog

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showAdvancedAchievementsCatalogView

- Kind: function
- Signature: (initAchievementIDs, achievementCategory, closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "initAchievementIDs", 
      "achievementCategory", 
      "closeCallback", 
      "parentScreen"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2807, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showAdvancedAchievementsView

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showBanWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showBarracks

- Kind: function
- Signature: (location=, nationID=, tankType=, role=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "location", 
      "nationID", 
      "tankType", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showBattleMatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showBattlePass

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

### notification.actions_handlers.showBlueprintsSalePage

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showChallenges

- Kind: function
- Signature: (challengeID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "challengeID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showCollectionAwardsWindow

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

### notification.actions_handlers.showCollectionWindow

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

### notification.actions_handlers.showCollectionsMainPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showCrewPostProgressionView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showDelayedReward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showEpicBattlesAfterBattleWindow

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

### notification.actions_handlers.showExchangeFreeXPWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showExchangeGoldWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showMissionsMapboxProgression

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showPenaltyWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showPersonalMission

- Kind: function
- Signature: (missionID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "missionID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showPersonalMissionMainWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "operationID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 3069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showPetStorageView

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

### notification.actions_handlers.showPrestigeOnboardingWindow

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

### notification.actions_handlers.showPrestigeVehicleStats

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

### notification.actions_handlers.showProgressiveRewardWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showRankedYearAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "rawAwards", 
      "points", 
      "useQueue", 
      "showRemainedSelection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showSeniorityVehicleSelectionFlow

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

### notification.actions_handlers.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showSteamConfirmEmailOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showSubscriptionsPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.showTrophiesView

- Kind: function
- Signature: (closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "closeCallback", 
      "parentScreen"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2824, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showWarningWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.actions_handlers.showWinbackSelectRewardView

- Kind: function
- Signature: (selectableBonusTokens=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "selectableBonusTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.actions_handlers.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.actions_handlers.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- 2026-12-17T13:08:29Z | runtime_introspection | Read-only REPL inventory: 972 symbols and 934 relationships.
