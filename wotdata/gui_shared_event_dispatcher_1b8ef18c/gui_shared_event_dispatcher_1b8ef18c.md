# gui.shared.event_dispatcher runtime API

- Module: gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:00Z
- Symbols: 903
- Resources: 0

## Runtime symbols

### gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 393, 
  "attribute_names": [
    "AccountSettingsHelper", 
    "AsyncReturn", 
    "BOOSTER_CONSTANTS", 
    "BoosterActivator", 
    "BrowserLobbyTopState", 
    "CLANS_ALIASES", 
    "CREW_WELCOME_SCREEN_BATTLES_COUNT", 
    "CTRL_ENTITY_TYPE", 
    "CongratsWindow", 
    "Currency", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "DisplayFlags", 
    "EPICBATTLES_ALIASES", 
    "EVENT_BUS_SCOPE", 
    "EventNotificationCommand", 
    "ExitFromShellsConfirm", 
    "GUI_SETTINGS", 
    "GameSeasonType", 
    "GuiImplViewLoadParams", 
    "GuiSettingsBehavior", 
    "HeroTankPreviewAppearance", 
    "I18nConfirmDialogMeta", 
    "I18nInfoDialogMeta", 
    "IAppLoader", 
    "IBattlePassController", 
    "IBoostersController", 
    "IBrowserController", 
    "IClanNotificationController", 
    "ICollectionsSystemController", 
    "IGoodiesCache", 
    "IGuiLoader", 
    "IHeroTankController", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IMarathonEventsController", 
    "INotificationWindowController", 
    "IPetSystemController", 
    "IReferralProgramController", 
    "ISeniorityAwardsController", 
    "ITEM_TYPES", 
    "IntroKeys", 
    "LOG_WARNING", 
    "LUI_RULES", 
    "LobbyNotificationWindow", 
    "LobbyWindow", 
    "MAPBOX_ALIASES", 
    "MONEY_UNDEFINED", 
    "Money", 
    "NAMES", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "NotificationEvent", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PM_BRANCH", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "QUESTS_ALIASES", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "REQ_CRITERIA", 
    "RefillShells", 
    "RentType", 
    "SFViewLoadParams", 
    "SFWindow", 
    "STORAGE_CONSTANTS", 
    "ScopeTemplates", 
    "SellModuleMeta", 
    "SettingsTabIndex", 
    "SoftException", 
    "Steam", 
    "SystemMessages", 
    "TROPHIES_ACHIEVEMENT_ID", 
    "TankSetupConfirmDialog", 
    "TankSetupExitConfirmDialog", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewKey", 
    "Window", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowNotificationCommand", 
    "WindowStatus", 
    "_doPurchaseOffer", 
    "_getModuleInfoViewName", 
    "_killOldView", 
    "_logger", 
    "_purchaseOffer", 
    "_queueAvailableSeniorityRewards", 
    "_queueSeniorityExtraRewards", 
    "absolute_import", 
    "adisp", 
    "animateHangar", 
    "attrgetter", 
    "backport", 
    "changeAppResolution", 
    "closeViewsWithFlags", 
    "dependency", 
    "events", 
    "findAndLoadWindow", 
    "first", 
    "g_clanCache", 
    "g_eventBus", 
    "getBuyBattlePassUrl", 
    "getBuyCollectibleVehiclesUrl", 
    "getClanQuestURL", 
    "getClientControlledCloseCtx", 
    "getNationLessName", 
    "getParentWindow", 
    "getPlayerSeniorityAwardsUrl", 
    "getReferralProgramURL", 
    "getSettingsWindowAlias", 
    "getShopURL", 
    "getTelecomRentVehicleUrl", 
    "getUniqueViewName", 
    "getUserName", 
    "getViewName", 
    "goToHeroTankOnScene", 
    "hideBattleResults", 
    "hideSquadWindow", 
    "hideVehiclePreview", 
    "hideWebBrowser", 
    "hideWebBrowserOverlay", 
    "isPopupsWindowsOpenDisabled", 
    "logging", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "notifyBattleResultsPosted", 
    "openManualPage", 
    "openPaymentLink", 
    "openPetEventFullscreenWindow", 
    "parseIntCompactDescr", 
    "pointcutable", 
    "requestProfile", 
    "runSalesChain", 
    "selectVehicleInHangar", 
    "shouldRedirectToSteamInfoPage", 
    "showAccelerateCrewTrainingDialog", 
    "showAchievementCustomisationEditView", 
    "showAchievementEditView", 
    "showActiveTestConfirmDialog", 
    "showAdvancedAchievementsCatalogView", 
    "showAdvancedAchievementsRewardView", 
    "showAdvancedAchievementsView", 
    "showAlternateConfigurationDialog", 
    "showAmmunitionSetupView", 
    "showAnimatedDogTags", 
    "showAttachmentsSetPreview", 
    "showAwardWindow", 
    "showBadgeInvoiceAwardWindow", 
    "showBadges", 
    "showBarracks", 
    "showBattleAbilitiesConfirmDialog", 
    "showBattleBoosterBuyDialog", 
    "showBattleBoosterSellDialog", 
    "showBattleMattersReward", 
    "showBattlePass", 
    "showBattlePassActivateChapterConfirmDialog", 
    "showBattlePassAwardsWindow", 
    "showBattlePassHowToEarnPointsView", 
    "showBattlePassRewardsSelectionWindow", 
    "showBattlePassStyleProgressionPreview", 
    "showBattlePassTankmenVoiceover", 
    "showBattlePassVehicleAwardWindow", 
    "showBattleResultsWindow", 
    "showBlueprintView", 
    "showBlueprintsExchangeOverlay", 
    "showBlueprintsSalePage", 
    "showBonusDelayedConfirmationDialog", 
    "showBoosterActivateDialog", 
    "showBoostersActivation", 
    "showBrowserOverlayView", 
    "showBubbleTooltip", 
    "showBuyBattlePassOverlay", 
    "showBuyGoldForRentWebOverlay", 
    "showBuyModuleDialog", 
    "showBuyProductOverlay", 
    "showChallengesActionConfirmDialog", 
    "showChallengesAwardsWindow", 
    "showChangeCrewMember", 
    "showChangeVehicleNationDialog", 
    "showClanInvitesWindow", 
    "showClanPersonalInvitesWindow", 
    "showClanProfileWindow", 
    "showClanQuestWindow", 
    "showClanSearchWindow", 
    "showClanSendInviteWindow", 
    "showCollectibleVehicles", 
    "showCollectionAwardsWindow", 
    "showCollectionItemPreviewWindow", 
    "showCollectionWindow", 
    "showCollectionsIntro", 
    "showCollectionsMainPage", 
    "showCollector20RewardWindow", 
    "showCompareAmmunitionSelectorView", 
    "showConfigurableShopVehiclePreview", 
    "showConfigurableVehiclePreview", 
    "showCongrats", 
    "showConversionAwardsView", 
    "showCrewAboutView", 
    "showCrewPostProgressionView", 
    "showCrystalWindow", 
    "showCustomizationRarityAwardScreen", 
    "showDailyExpPageView", 
    "showDashboardView", 
    "showDeconstructionDeviceDialog", 
    "showDeconstructionDeviceWindow", 
    "showDeconstructionMultDeviceDialog", 
    "showDedicationRewardWindow", 
    "showDelayedReward", 
    "showDestroyPairModificationsDialog", 
    "showDialog", 
    "showDogTagCustomizationConfirmDialog", 
    "showDogTags", 
    "showDynamicButtonInfoDialogBuilder", 
    "showEasyTankEquipScreen", 
    "showEliteWindow", 
    "showEpicBattlesAfterBattleWindow", 
    "showEpicBattlesPrimeTimeWindow", 
    "showEpicRewardsSelectionWindow", 
    "showExchangeCurrencyWindow", 
    "showExchangeCurrencyWindowModal", 
    "showExchangeFreeXPWindow", 
    "showExchangeGoldWindow", 
    "showExchangeToApplyEasyTankEquipDialog", 
    "showExchangeXPDialogWindow", 
    "showExchangeXPWindow", 
    "showExitFromShellsDialog", 
    "showFillAllPerksDialog", 
    "showFrontlineAwards", 
    "showFrontlineConfirmDialog", 
    "showFrontlineInfoWindow", 
    "showFrontlinePostBattleResultsWindow", 
    "showFrontlineWelcomeWindow", 
    "showGoodieInfo", 
    "showHangar", 
    "showHeroTankPreview", 
    "showIdleCrewBonusDialog", 
    "showJunkTankmen", 
    "showJunkTankmenConversion", 
    "showLegacyBattleResultsWindow", 
    "showLobbyMenu", 
    "showLootBox", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry", 
    "showMapboxAward", 
    "showMapboxIntro", 
    "showMapboxPrimeTimeWindow", 
    "showMapboxSurvey", 
    "showMapsBlacklistView", 
    "showMapsTrainingPage", 
    "showMapsTrainingQueue", 
    "showMapsTrainingResultsWindow", 
    "showMarathonRewardScreen", 
    "showMarathonVehiclePreview", 
    "showMentorAssignment", 
    "showMissionAwardWindow", 
    "showMissionHubIntroWindow", 
    "showModeSelectorWindow", 
    "showModuleInfo", 
    "showMultiAwardWindow", 
    "showNeedRepairDialog", 
    "showOfferGiftDialog", 
    "showOfferGiftVehiclePreview", 
    "showOfferGiftsWindow", 
    "showOfferRewardWindow", 
    "showOnboardingView", 
    "showOptDeviceCommonWindowDialog", 
    "showOptionalDeviceDemount", 
    "showOptionalDeviceDemountFromSlot", 
    "showOptionalDeviceDemo

### gui.shared.event_dispatcher.AccountSettingsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isWelcomeScreenShown", 
    "settingsCore", 
    "welcomeScreenShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.AccountSettingsHelper.isWelcomeScreenShown

- Kind: method
- Signature: (cls, screen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.AccountSettingsHelper"
}

### gui.shared.event_dispatcher.AccountSettingsHelper.welcomeScreenShown

- Kind: method
- Signature: (cls, screen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.AccountSettingsHelper"
}

### gui.shared.event_dispatcher.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.shared.event_dispatcher.BOOSTER_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BOOSTER_ACTIVATION_CONFORMATION_TEXT_KEY", 
    "BOOSTER_REPLACE_CONFORMATION_TEXT_KEY", 
    "RENDERER_STATES", 
    "RENDERER_STATE_DEFAULT", 
    "RENDERER_STATE_SHOP", 
    "SLOT_ADD_UI", 
    "SLOT_UI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.BoosterActivator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

### gui.shared.event_dispatcher.BoosterActivator._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BoosterActivator"
}

### gui.shared.event_dispatcher.BoosterActivator._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BoosterActivator"
}

### gui.shared.event_dispatcher.BoosterActivator._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BoosterActivator"
}

### gui.shared.event_dispatcher.BrowserLobbyTopState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "goTo", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.shared.event_dispatcher.BrowserLobbyTopState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BrowserLobbyTopState"
}

### gui.shared.event_dispatcher.BrowserLobbyTopState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BrowserLobbyTopState"
}

### gui.shared.event_dispatcher.BrowserLobbyTopState.goTo

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BrowserLobbyTopState"
}

### gui.shared.event_dispatcher.BrowserLobbyTopState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.BrowserLobbyTopState"
}

### gui.shared.event_dispatcher.CLANS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "CLAN_PERSONAL_INVITES_VIEW_ALIAS", 
    "CLAN_PERSONAL_INVITES_WINDOW_PY", 
    "CLAN_PERSONAL_INVITES_WINDOW_UI", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_VIEW_ALIAS", 
    "CLAN_PROFILE_INVITES_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_UI", 
    "CLAN_PROFILE_PERSONNEL_VIEW_ALIAS", 
    "CLAN_PROFILE_PERSONNEL_VIEW_LINKAGE", 
    "CLAN_PROFILE_PROVINCE_RENDERER", 
    "CLAN_PROFILE_REQUESTS_VIEW_ALIAS", 
    "CLAN_PROFILE_REQUESTS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SELF_PROVINCE_RENDERER", 
    "CLAN_PROFILE_SEND_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_ALIAS", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SUMMARY_VIEW_ALIAS", 
    "CLAN_PROFILE_SUMMARY_VIEW_LINKAGE", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_ALIAS", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_LINKAGE", 
    "CLAN_SEARCH_INFO_PY", 
    "CLAN_SEARCH_WINDOW_PY", 
    "INVITE_WINDOW_DUMMY_NO_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ALL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_PROCESSED", 
    "INVITE_WINDOW_DUMMY_NO_PERSONAL_INVITES", 
    "INVITE_WINDOW_DUMMY_NO_PROCESSED", 
    "INVITE_WINDOW_DUMMY_SERVER_ERROR", 
    "INVITE_WINDOW_FILTER_ACTUAL", 
    "INVITE_WINDOW_FILTER_ALL", 
    "INVITE_WINDOW_FILTER_EXPIRED", 
    "INVITE_WINDOW_FILTER_PROCESSED", 
    "INVITE_WINDOW_INVITES_FILTERS", 
    "INVITE_WINDOW_REQUESTS_FILTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.CREW_WELCOME_SCREEN_BATTLES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.event_dispatcher.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.CongratsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.shared.event_dispatcher.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.shared.event_dispatcher.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Currency"
}

### gui.shared.event_dispatcher.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Currency"
}

### gui.shared.event_dispatcher.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Currency"
}

### gui.shared.event_dispatcher.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.DisplayFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLERESPONSIVECONTENTPOSITION", 
    "RESPONSIVECLOSEPOSITION", 
    "RESPONSIVEHEADER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.event_dispatcher.EPICBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EPIC_BATTLES_ENTRY_POINT", 
    "EPIC_BATTLES_PRIME_TIME_ALIAS", 
    "EPIC_BATTLES_PROGRESS_INFO_ALIAS", 
    "EPIC_BATTLES_VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.EVENT_BUS_SCOPE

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

### gui.shared.event_dispatcher.EventNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### gui.shared.event_dispatcher.EventNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.EventNotificationCommand"
}

### gui.shared.event_dispatcher.EventNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.EventNotificationCommand"
}

### gui.shared.event_dispatcher.EventNotificationCommand.getEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.EventNotificationCommand"
}

### gui.shared.event_dispatcher.EventNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.EventNotificationCommand"
}

### gui.shared.event_dispatcher.EventNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.EventNotificationCommand"
}

### gui.shared.event_dispatcher.ExitFromShellsConfirm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExitFromShellsConfirm__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
  ]
}

### gui.shared.event_dispatcher.ExitFromShellsConfirm._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ExitFromShellsConfirm"
}

### gui.shared.event_dispatcher.ExitFromShellsConfirm._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ExitFromShellsConfirm"
}

### gui.shared.event_dispatcher.ExitFromShellsConfirm._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ExitFromShellsConfirm"
}

### gui.shared.event_dispatcher.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.shared.event_dispatcher.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.GuiImplViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GuiImplViewLoadParams__scope", 
    "_GuiImplViewLoadParams__viewClass", 
    "scope", 
    "uiImpl", 
    "viewClass"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.shared.event_dispatcher.GuiImplViewLoadParams.scope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.GuiImplViewLoadParams"
}

### gui.shared.event_dispatcher.GuiImplViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.GuiImplViewLoadParams"
}

### gui.shared.event_dispatcher.GuiImplViewLoadParams.viewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.GuiImplViewLoadParams"
}

### gui.shared.event_dispatcher.GuiSettingsBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.event_dispatcher.HeroTankPreviewAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "refreshVehicle", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle.PreviewAppearance"
  ]
}

### gui.shared.event_dispatcher.HeroTankPreviewAppearance.refreshVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.HeroTankPreviewAppearance"
}

### gui.shared.event_dispatcher.HeroTankPreviewAppearance.vehicleEntityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.HeroTankPreviewAppearance"
}

### gui.shared.event_dispatcher.I18nConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.shared.event_dispatcher.I18nInfoDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.shared.event_dispatcher.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

### gui.shared.event_dispatcher.IBattlePassController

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

### gui.shared.event_dispatcher.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBattlePassController"
}

### gui.shared.event_dispatcher.IBoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.IBoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

### gui.shared.event_dispatcher.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

### gui.shared.event_dispatcher.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

### gui.shared.event_dispatcher.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

### gui.shared.event_dispatcher.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

### gui.shared.event_dispatcher.IBrowserController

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

### gui.shared.event_dispatcher.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBrowserController"
}

### gui.shared.event_dispatcher.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBrowserController"
}

### gui.shared.event_dispatcher.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBrowserController"
}

### gui.shared.event_dispatcher.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBrowserController"
}

### gui.shared.event_dispatcher.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBrowserController"
}

### gui.shared.event_dispatcher.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IBrowserController"
}

### gui.shared.event_dispatcher.IClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IClanNotificationController"
}

### gui.shared.event_dispatcher.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IClanNotificationController"
}

### gui.shared.event_dispatcher.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IClanNotificationController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController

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

### gui.shared.event_dispatcher.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

### gui.shared.event_dispatcher.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.shared.event_dispatcher.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGoodiesCache"
}

### gui.shared.event_dispatcher.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IGuiLoader"
}

### gui.shared.event_dispatcher.IHeroTankController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentFromBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IHeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IHeroTankController"
}

### gui.shared.event_dispatcher.IItemsCache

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

### gui.shared.event_dispatcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IItemsCache"
}

### gui.shared.event_dispatcher.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILimitedUIController"
}

### gui.shared.event_dispatcher.ILobbyContext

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

### gui.shared.event_dispatcher.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ILobbyContext"
}

### gui.shared.event_dispatcher.IMarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.IMarathonEventsController.addMarathon

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IMarathonEventsController"
}

### gui.shared.event_dispatcher.INotificationWindowController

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

### gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.INotificationWindowController"
}

### gui.shared.event_dispatcher.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

### gui.shared.event_dispatcher.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.event_dispatcher.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

### gui.shared.event_dispatcher.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

### gui.shared.event_dispatcher.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

### gui.shared.event_dispatcher.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

### gui.shared.event_dispatcher.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

### gui.shared.event_dispatcher.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController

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

### gui.shared.event_dispatcher.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

### gui.shared.event_dispatcher.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.shared.event_dispatcher.IntroKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "OPERATION_INTRO_VIEW", 
    "PM3_MAIN_INTRO_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.event_dispatcher.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.shared.event_dispatcher.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.LobbyNotificationWindow"
}

### gui.shared.event_dispatcher.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.LobbyNotificationWindow"
}

### gui.shared.event_dispatcher.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.shared.event_dispatcher.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.LobbyWindow"
}

### gui.shared.event_dispatcher.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.LobbyWindow"
}

### gui.shared.event_dispatcher.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.LobbyWindow"
}

### gui.shared.event_dispatcher.MAPBOX_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MAPBOX_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Money"
}

### gui.shared.event_dispatcher.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.event_dispatcher.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.event_dispatcher.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.event_dispatcher.NotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.NotificationEvent.isEventSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.NotificationEvent"
}

### gui.shared.event_dispatcher.PERSONAL_MISSIONS_ALIASES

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

### gui.shared.event_dispatcher.PM_BRANCH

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

### gui.shared.event_dispatcher.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.QUESTS_ALIASES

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

### gui.shared.event_dispatcher.RANKEDBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.REQ_CRITERIA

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

### gui.shared.event_dispatcher.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

### gui.shared.event_dispatcher.RefillShells

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_RefillShells__price", 
    "_RefillShells__shells", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.shared.event_dispatcher.RefillShells._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RefillShells.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

### gui.shared.event_dispatcher.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.SFViewLoadParams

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

### gui.shared.event_dispatcher.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.SFViewLoadParams"
}

### gui.shared.event_dispatcher.SFWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.shared.event_dispatcher.SFWindow._SFWindow__onViewDispose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.isParamsEqual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.setViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.SFWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.SFWindow"
}

### gui.shared.event_dispatcher.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.SellModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

### gui.shared.event_dispatcher.SellModuleMeta.getActionVO

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

### gui.shared.event_dispatcher.SellModuleMeta.getActualPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

### gui.shared.event_dispatcher.SellModuleMeta.getDefaultPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

### gui.shared.event_dispatcher.SellModuleMeta.getDefaultValue

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

### gui.shared.event_dispatcher.SellModuleMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

### gui.shared.event_dispatcher.SellModuleMeta.submit

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

### gui.shared.event_dispatcher.SettingsTabIndex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AIM", 
    "CONTROL", 
    "FEEDBACK", 
    "GAME", 
    "GRAPHICS", 
    "MARKERS", 
    "SOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.SoftException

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

### gui.shared.event_dispatcher.TROPHIES_ACHIEVEMENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_TankSetupConfirmDialog__items", 
    "_TankSetupConfirmDialog__startState", 
    "_TankSetupConfirmDialog__totalPrice", 
    "_TankSetupConfirmDialog__vehicleInvID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_itemsType", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "_transitToExchange", 
    "items", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupConfirmDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.TankSetupConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_TankSetupExitConfirmDialog__isChangedInInventory", 
    "_TankSetupExitConfirmDialog__isNeedToCheckCount", 
    "_TankSetupExitConfirmDialog__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onInventoryResync", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
  ]
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupExitConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupExitConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupExitConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupExitConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupExitConfirmDialog"
}

### gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.TankSetupExitConfirmDialog"
}

### gui.shared.event_dispatcher.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

### gui.shared.event_dispatcher.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

### gui.shared.event_dispatcher.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

### gui.shared.event_dispatcher.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

### gui.shared.event_dispatcher.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

### gui.shared.event_dispatcher.VIEW_ALIAS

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

### gui.shared.event_dispatcher.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.event_dispatcher.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.ViewFlags"
}

### gui.shared.event_dispatcher.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.shared.event_dispatcher.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.shared.event_dispatcher.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.Window"
}

### gui.shared.event_dispatcher.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.event_dispatcher.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.event_dispatcher.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.WindowNotificationCommand"
}

### gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.WindowNotificationCommand"
}

### gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.WindowNotificationCommand"
}

### gui.shared.event_dispatcher.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_dispatcher.WindowNotificationCommand"
}

### gui.shared.event_dispatcher.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.event_dispatcher._doPurchaseOffer

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher._getModuleInfoViewName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher._killOldView

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher._logger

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

### gui.shared.event_dispatcher._purchaseOffer

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher._queueAvailableSeniorityRewards

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher._queueSeniorityExtraRewards

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.animateHangar

- Kind: function
- Signature: (isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.attrgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_dispatcher.changeAppResolution

- Kind: function
- Signature: (width, height, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.closeViewsWithFlags

- Kind: function
- Signature: (ignoreViews, viewFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.findAndLoadWindow

- Kind: function
- Signature: (useQueue, windowType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.shared.event_dispatcher.getBuyBattlePassUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getBuyCollectibleVehiclesUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getClanQuestURL

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getClientControlledCloseCtx

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getParentWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getPlayerSeniorityAwardsUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getReferralProgramURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getSettingsWindowAlias

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getShopURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getTelecomRentVehicleUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getUniqueViewName

- Kind: function
- Signature: (viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.getViewName

- Kind: function
- Signature: (viewAlias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.goToHeroTankOnScene

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.hideBattleResults

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.hideSquadWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.hideVehiclePreview

- Kind: function
- Signature: (back=True, close=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.hideWebBrowser

- Kind: function
- Signature: (browserID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.hideWebBrowserOverlay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.isPopupsWindowsOpenDisabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.mayObtainForMoney

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.mayObtainWithMoneyExchange

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.notifyBattleResultsPosted

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.openManualPage

- Kind: function
- Signature: (chapterIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.openPaymentLink

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.openPetEventFullscreenWindow

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.pointcutable

- Kind: function
- Signature: (pointcutTag=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.requestProfile

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.runSalesChain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.shouldRedirectToSteamInfoPage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAccelerateCrewTrainingDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAchievementCustomisationEditView

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAchievementEditView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showActiveTestConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAdvancedAchievementsCatalogView

- Kind: function
- Signature: (initAchievementIDs, achievementCategory, closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAdvancedAchievementsRewardView

- Kind: function
- Signature: (bonusTuples, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAdvancedAchievementsView

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAlternateConfigurationDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAmmunitionSetupView

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAnimatedDogTags

- Kind: function
- Signature: (initBackgroundId=0, initEngravingId=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAttachmentsSetPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBadgeInvoiceAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBadges

- Kind: function
- Signature: (backViewName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBarracks

- Kind: function
- Signature: (location=, nationID=, tankType=, role=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattleAbilitiesConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattleBoosterBuyDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattleBoosterSellDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattleMattersReward

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePass

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassActivateChapterConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassAwardsWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassHowToEarnPointsView

- Kind: function
- Signature: (chapterID=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassRewardsSelectionWindow

- Kind: function
- Signature: (chapterID=0, level=0, onRewardsReceivedCallback=, onCloseCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassStyleProgressionPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassTankmenVoiceover

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattlePassVehicleAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBlueprintView

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBlueprintsExchangeOverlay

- Kind: function
- Signature: (url=, parent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBlueprintsSalePage

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBonusDelayedConfirmationDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBoosterActivateDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBoostersActivation

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBrowserOverlayView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBubbleTooltip

- Kind: function
- Signature: (msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBuyBattlePassOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBuyGoldForRentWebOverlay

- Kind: function
- Signature: (fullPrice, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBuyModuleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showBuyProductOverlay

- Kind: function
- Signature: (params=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showChallengesActionConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showChallengesAwardsWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showChangeCrewMember

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showChangeVehicleNationDialog

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showClanInvitesWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showClanPersonalInvitesWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showClanProfileWindow

- Kind: function
- Signature: (clanDbID, clanAbbrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showClanQuestWindow

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showClanSearchWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showClanSendInviteWindow

- Kind: function
- Signature: (clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollectibleVehicles

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollectionAwardsWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollectionItemPreviewWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollectionWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollectionsIntro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollectionsMainPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCollector20RewardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCompareAmmunitionSelectorView

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showConfigurableShopVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showConfigurableVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCongrats

- Kind: function
- Signature: (context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showConversionAwardsView

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCrewAboutView

- Kind: function
- Signature: (navigateFrom=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCrewPostProgressionView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCrystalWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showCustomizationRarityAwardScreen

- Kind: function
- Signature: (element, isFirstEntry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDailyExpPageView

- Kind: function
- Signature: (exitEvent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDashboardView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDeconstructionDeviceDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDeconstructionDeviceWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDeconstructionMultDeviceDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDedicationRewardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDelayedReward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDestroyPairModificationsDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDogTagCustomizationConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDogTags

- Kind: function
- Signature: (compID=-1, makeTopView=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showDynamicButtonInfoDialogBuilder

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showEasyTankEquipScreen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showEliteWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showEpicBattlesAfterBattleWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showEpicBattlesPrimeTimeWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showEpicRewardsSelectionWindow

- Kind: function
- Signature: (onRewardsReceivedCallback=, onCloseCallback=, onLoadedCallback=, isAutoDestroyWindowsOnReceivedRewards=True, level=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeCurrencyWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeCurrencyWindowModal

- Kind: function
- Signature: (**ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeFreeXPWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeGoldWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeToApplyEasyTankEquipDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeXPDialogWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExchangeXPWindow

- Kind: function
- Signature: (needXP=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showExitFromShellsDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showFillAllPerksDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showFrontlineAwards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showFrontlineConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showFrontlineInfoWindow

- Kind: function
- Signature: (autoscrollSection=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showFrontlinePostBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showFrontlineWelcomeWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showGoodieInfo

- Kind: function
- Signature: (goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showHeroTankPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showIdleCrewBonusDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showJunkTankmen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showJunkTankmenConversion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showLegacyBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showLobbyMenu

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showLootBox

- Kind: function
- Signature: (lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showLootBoxBuyWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showLootBoxEntry

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapboxAward

- Kind: function
- Signature: (numBattles, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapboxIntro

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapboxPrimeTimeWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapboxSurvey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapsBlacklistView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapsTrainingPage

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapsTrainingQueue

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMapsTrainingResultsWindow

- Kind: function
- Signature: (arenaUniqueID, isFromNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMarathonRewardScreen

- Kind: function
- Signature: (marathonPrefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMarathonVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMentorAssignment

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMissionAwardWindow

- Kind: function
- Signature: (award)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMissionHubIntroWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showModeSelectorWindow

- Kind: function
- Signature: (provider=, subSelectorCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showModuleInfo

- Kind: function
- Signature: (itemCD, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showMultiAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showNeedRepairDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOfferGiftDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOfferGiftVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOfferGiftsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOfferRewardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOnboardingView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOptDeviceCommonWindowDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOptionalDeviceDemount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOptionalDeviceDemountFromSlot

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOptionalDeviceDemountSinglePrice

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showOptionalDeviceDestroy

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPEWelcomeScreen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPM30IntroWindow

- Kind: function
- Signature: (force=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPM30OperationAssemblingVideoWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPMAdvancedRewardsWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalCase

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalMissionCampaignSelectorWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalMissionChain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalMissionMainWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalMissionsQuestAwardScreen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalReservesInfomationScreen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPersonalReservesIntro

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPetEventView

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPetInfoPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPetStorageView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPiggyBankView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPlatoonInfoDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPlatoonWarningDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPostProgressionPairModDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPostProgressionResearchDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPrebattleHintsConfirmWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPrebattleHintsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showPreformattedDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showProfileWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showProgressionRequiredStyleUnlockedWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showProgressiveItemsRewardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showProgressiveItemsView

- Kind: function
- Signature: (itemIntCD=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showProgressiveRewardAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showProgressiveRewardWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showQuickTraining

- Kind: function
- Signature: (tankmanInvID=-1, vehicleInvID=-1, previousViewID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedBattleIntro

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedBattleResultsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedPrimeTimeWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedSeasonCompleteView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedSelectableReward

- Kind: function
- Signature: (rewards=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedYearAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRankedYearLBAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRecruitConfirmIrrelevantConversionDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showReferralProgramWindow

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRefillShellsDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showRerollBoxDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showResSimpleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showResearchConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showResearchView

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showResetAllPerksDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSellDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSeniorityAwards

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSeniorityRewardAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSeniorityRewardVehiclesWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSeniorityVehicleSelectionFlow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showServiceRecordWindow

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSettingsWindow

- Kind: function
- Signature: (redefinedKeyMode=False, tabIndex=, isBattleSettings=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showShop

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showShowcaseStyleBuyingPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSkillSelectWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSkillsTraining

- Kind: function
- Signature: (tankmanInvID, role, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSteamAddEmailOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSteamConfirmEmailOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSteamEmailConfirmRewardsView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSteamRedirectWotPlus

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStorage

- Kind: function
- Signature: (defaultSection=for_sell, tabId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStorageBoosterInfo

- Kind: function
- Signature: (boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStorageModuleInfo

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStrongholds

- Kind: function
- Signature: (url=, reloadView=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStyleBuyingPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showStyleProgressionPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showSubscriptionsPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTankChange

- Kind: function
- Signature: (tankmanInvID=-1, slotIDX=-1, previousViewID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTankPremiumAboutPage

- Kind: function
- Signature: (alias=overlayBrowserView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTankSetupConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTankSetupExitConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTankwomanRecruitAwardDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTechTree

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTelecomRentDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTelecomRentalPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTokenRecruitDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showTrophiesView

- Kind: function
- Signature: (closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVanityRarityAwardScreen

- Kind: function
- Signature: (element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehPostProgressionCmpView

- Kind: function
- Signature: (vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehPostProgressionView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehSkillTreeIntro

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleBuyDialog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleCompare

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubArmor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubMechanicsVideo

- Kind: function
- Signature: (mechanicsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubModules

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubOverview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubStats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubVehSkillTree

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleHubVehSkillTreePrestige

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleInfo

- Kind: function
- Signature: (vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehiclePreviewWithoutBottomPanel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleRentDialog

- Kind: function
- Signature: (intCD, rentType, nums, seasonType, price, buyParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleSellDialog

- Kind: function
- Signature: (vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehicleStats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showVehiclesSidebarDialogWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showViewByAlias

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showWinbackIntroView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showWinbackSelectRewardView

- Kind: function
- Signature: (selectableBonusTokens=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showWithoutAwardListOperationIntroWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showWotPlusInfoPage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showWotPlusProductPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.showWotPlusSteamSubscriptionManagementPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.stopTutorial

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.waitShowOverlay

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_dispatcher.wg_await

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

- gui.shared.event_dispatcher.AccountSettingsHelper — DECLARES_METHOD → gui.shared.event_dispatcher.AccountSettingsHelper.isWelcomeScreenShown (Runtime class dictionary)
- gui.shared.event_dispatcher.AccountSettingsHelper — DECLARES_METHOD → gui.shared.event_dispatcher.AccountSettingsHelper.welcomeScreenShown (Runtime class dictionary)
- gui.shared.event_dispatcher.AccountSettingsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.shared.event_dispatcher.BOOSTER_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.BoosterActivator — DECLARES_METHOD → gui.shared.event_dispatcher.BoosterActivator._getMsgCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.BoosterActivator — DECLARES_METHOD → gui.shared.event_dispatcher.BoosterActivator._request (Runtime class dictionary)
- gui.shared.event_dispatcher.BoosterActivator — DECLARES_METHOD → gui.shared.event_dispatcher.BoosterActivator._successHandler (Runtime class dictionary)
- gui.shared.event_dispatcher.BoosterActivator — INHERITS → gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.event_dispatcher.BrowserLobbyTopState — DECLARES_METHOD → gui.shared.event_dispatcher.BrowserLobbyTopState._getViewLoadCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState — DECLARES_METHOD → gui.shared.event_dispatcher.BrowserLobbyTopState._onEntered (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState — DECLARES_METHOD → gui.shared.event_dispatcher.BrowserLobbyTopState.goTo (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState — DECLARES_METHOD → gui.shared.event_dispatcher.BrowserLobbyTopState.serializeParams (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.shared.event_dispatcher.CLANS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.CongratsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.shared.event_dispatcher.Currency — DECLARES_METHOD → gui.shared.event_dispatcher.Currency.convertExternal (Runtime class dictionary)
- gui.shared.event_dispatcher.Currency — DECLARES_METHOD → gui.shared.event_dispatcher.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.event_dispatcher.Currency — DECLARES_METHOD → gui.shared.event_dispatcher.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.event_dispatcher.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.DisplayFlags — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.event_dispatcher.EPICBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.EventNotificationCommand.execute (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.EventNotificationCommand.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.EventNotificationCommand.init (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.shared.event_dispatcher.ExitFromShellsConfirm — DECLARES_METHOD → gui.shared.event_dispatcher.ExitFromShellsConfirm._getAdditionalData (Runtime class dictionary)
- gui.shared.event_dispatcher.ExitFromShellsConfirm — DECLARES_METHOD → gui.shared.event_dispatcher.ExitFromShellsConfirm._onCancelClicked (Runtime class dictionary)
- gui.shared.event_dispatcher.ExitFromShellsConfirm — DECLARES_METHOD → gui.shared.event_dispatcher.ExitFromShellsConfirm._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.ExitFromShellsConfirm — INHERITS → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells (Runtime class __bases__)
- gui.shared.event_dispatcher.GameSeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.shared.event_dispatcher.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.shared.event_dispatcher.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.shared.event_dispatcher.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.shared.event_dispatcher.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.shared.event_dispatcher.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.shared.event_dispatcher.GuiImplViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.shared.event_dispatcher.GuiSettingsBehavior — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.HeroTankPreviewAppearance — DECLARES_METHOD → gui.shared.event_dispatcher.HeroTankPreviewAppearance.refreshVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.HeroTankPreviewAppearance — DECLARES_PROPERTY → gui.shared.event_dispatcher.HeroTankPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- gui.shared.event_dispatcher.HeroTankPreviewAppearance — INHERITS → CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- gui.shared.event_dispatcher.I18nConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.shared.event_dispatcher.I18nInfoDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getState (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isBought (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isPaused (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isVisible (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — DECLARES_METHOD → gui.shared.event_dispatcher.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IBoostersController — DECLARES_METHOD → gui.shared.event_dispatcher.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController — DECLARES_METHOD → gui.shared.event_dispatcher.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController — DECLARES_METHOD → gui.shared.event_dispatcher.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController — DECLARES_METHOD → gui.shared.event_dispatcher.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController — DECLARES_METHOD → gui.shared.event_dispatcher.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IBrowserController — DECLARES_METHOD → gui.shared.event_dispatcher.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController — DECLARES_METHOD → gui.shared.event_dispatcher.IBrowserController.delBrowser (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController — DECLARES_METHOD → gui.shared.event_dispatcher.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController — DECLARES_METHOD → gui.shared.event_dispatcher.IBrowserController.getBrowser (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController — DECLARES_METHOD → gui.shared.event_dispatcher.IBrowserController.load (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController — DECLARES_METHOD → gui.shared.event_dispatcher.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IClanNotificationController — DECLARES_METHOD → gui.shared.event_dispatcher.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.shared.event_dispatcher.IClanNotificationController — DECLARES_METHOD → gui.shared.event_dispatcher.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.shared.event_dispatcher.IClanNotificationController — DECLARES_METHOD → gui.shared.event_dispatcher.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.shared.event_dispatcher.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.shared.event_dispatcher.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — DECLARES_METHOD → gui.shared.event_dispatcher.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — DECLARES_METHOD → gui.shared.event_dispatcher.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_METHOD → gui.shared.event_dispatcher.IItemsCache.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_METHOD → gui.shared.event_dispatcher.IItemsCache.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_METHOD → gui.shared.event_dispatcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_METHOD → gui.shared.event_dispatcher.IItemsCache.update (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_PROPERTY → gui.shared.event_dispatcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_PROPERTY → gui.shared.event_dispatcher.IItemsCache.items (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache — DECLARES_PROPERTY → gui.shared.event_dispatcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_METHOD → gui.shared.event_dispatcher.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILimitedUIController.isInited (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILimitedUIController.version (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.update (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_METHOD → gui.shared.event_dispatcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.event_dispatcher.ILobbyContext — DECLARES_PROPERTY → gui.shared.event_dispatcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.event_dispatcher.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — DECLARES_METHOD → gui.shared.event_dispatcher.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.shared.event_dispatcher.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.buyPet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.changePet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_METHOD → gui.shared.event_dispatcher.IPetSystemController.showEventView (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.commandSender (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.petProxy (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.requester (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IReferralProgramController — DECLARES_METHOD → gui.shared.event_dispatcher.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController — DECLARES_METHOD → gui.shared.event_dispatcher.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController — DECLARES_METHOD → gui.shared.event_dispatcher.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController — DECLARES_METHOD → gui.shared.event_dispatcher.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.IReferralProgramController — DECLARES_PROPERTY → gui.shared.event_dispatcher.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.shared.event_dispatcher.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_METHOD → gui.shared.event_dispatcher.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — DECLARES_PROPERTY → gui.shared.event_dispatcher.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IntroKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.event_dispatcher.LobbyNotificationWindow — DECLARES_METHOD → gui.shared.event_dispatcher.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyNotificationWindow — DECLARES_METHOD → gui.shared.event_dispatcher.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.shared.event_dispatcher.LobbyWindow — DECLARES_METHOD → gui.shared.event_dispatcher.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyWindow — DECLARES_METHOD → gui.shared.event_dispatcher.LobbyWindow._getParent (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyWindow — DECLARES_METHOD → gui.shared.event_dispatcher.LobbyWindow.getInstances (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.shared.event_dispatcher.MAPBOX_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money._Money__convert (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money._copy (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money._setValue (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.apply (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.copy (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.exchange (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.get (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.getCurrency (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.getNegative (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.getPositive (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.getShortage (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.getSignValue (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.hasMoney (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.isCompound (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.isDefined (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.isSet (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.items (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.iterallitems (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.iteritems (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.makeFrom (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.makeMoney (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.replace (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.replaceAll (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.toAbs (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.toDict (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.toDictsList (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.toNonNegative (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_METHOD → gui.shared.event_dispatcher.Money.toSignDict (Runtime class dictionary)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.bpcoin (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.credits (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.crystal (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.currencies (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.equipCoin (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.eventCoin (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — DECLARES_PROPERTY → gui.shared.event_dispatcher.Money.gold (Runtime property descriptor)
- gui.shared.event_dispatcher.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.NotificationEvent — DECLARES_METHOD → gui.shared.event_dispatcher.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.shared.event_dispatcher.NotificationEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.PERSONAL_MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.event_dispatcher.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — DECLARES_METHOD → gui.shared.event_dispatcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._buyNotRequiredAccept (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._exchangeComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._initialize (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._onInventoryResync (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_METHOD → gui.shared.event_dispatcher.RefillShells._stateToContent (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells — DECLARES_PROPERTY → gui.shared.event_dispatcher.RefillShells.viewModel (Runtime property descriptor)
- gui.shared.event_dispatcher.RefillShells — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.shared.event_dispatcher.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.SFViewLoadParams — DECLARES_PROPERTY → gui.shared.event_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.shared.event_dispatcher.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow.getName (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow.load (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow.setContent (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_METHOD → gui.shared.event_dispatcher.SFWindow.wait (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow — DECLARES_PROPERTY → gui.shared.event_dispatcher.SFWindow.content (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow — DECLARES_PROPERTY → gui.shared.event_dispatcher.SFWindow.loadParams (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow — DECLARES_PROPERTY → gui.shared.event_dispatcher.SFWindow.showingStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow — DECLARES_PROPERTY → gui.shared.event_dispatcher.SFWindow.windowStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.shared.event_dispatcher.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.SellModuleMeta — DECLARES_METHOD → gui.shared.event_dispatcher.SellModuleMeta.getActionVO (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta — DECLARES_METHOD → gui.shared.event_dispatcher.SellModuleMeta.getActualPrices (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta — DECLARES_METHOD → gui.shared.event_dispatcher.SellModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta — DECLARES_METHOD → gui.shared.event_dispatcher.SellModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta — DECLARES_METHOD → gui.shared.event_dispatcher.SellModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta — DECLARES_METHOD → gui.shared.event_dispatcher.SellModuleMeta.submit (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.shared.event_dispatcher.SettingsTabIndex — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._buyNotRequiredAccept (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._exchangeComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._initialize (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._stateToContent (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupConfirmDialog._transitToExchange (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_PROPERTY → gui.shared.event_dispatcher.TankSetupConfirmDialog.items (Runtime property descriptor)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — DECLARES_PROPERTY → gui.shared.event_dispatcher.TankSetupConfirmDialog.viewModel (Runtime property descriptor)
- gui.shared.event_dispatcher.TankSetupConfirmDialog — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupExitConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onCancelClicked (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog — INHERITS → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog (Runtime class __bases__)
- gui.shared.event_dispatcher.URLMacros — DECLARES_METHOD → gui.shared.event_dispatcher.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros — DECLARES_METHOD → gui.shared.event_dispatcher.URLMacros._replace (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros — DECLARES_METHOD → gui.shared.event_dispatcher.URLMacros.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros — DECLARES_METHOD → gui.shared.event_dispatcher.URLMacros.hasMarcos (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros — DECLARES_METHOD → gui.shared.event_dispatcher.URLMacros.parse (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.shared.event_dispatcher.ViewFlags — DECLARES_METHOD → gui.shared.event_dispatcher.ViewFlags.getViewType (Runtime class dictionary)
- gui.shared.event_dispatcher.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.shared.event_dispatcher.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.shared.event_dispatcher.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._Window__attachToContent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._Window__detachFromContent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cFini (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cFocusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cInit (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cPositionChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cResized (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._initialize (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onContentReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onContentReleased (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onDecoratorReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onDecoratorReleased (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onFocus (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onHidden (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._onShown (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window._swapShowingStates (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.canBeClosed (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.checkWindowFlags (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.destroy (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.getName (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.hide (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.isHidden (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.isModal (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.load (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.reload (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.resetLayer (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.setContent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.setDecorator (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.setLayer (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.setParent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.show (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_METHOD → gui.shared.event_dispatcher.Window.tryFocus (Runtime class dictionary)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.content (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.decorator (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.globalPosition (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.isFocused (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.isReady (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.layer (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.modalityFlag (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.parent (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.position (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.showingStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.size (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.stateFlag (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.typeFlag (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.uniqueID (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.windowFlags (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — DECLARES_PROPERTY → gui.shared.event_dispatcher.Window.windowStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.shared.event_dispatcher.attrgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.event_dispatcher — IMPORTS → Steam (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → adisp (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.event_dispatcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:00Z | runtime_introspection | Read-only REPL inventory: 903 symbols and 620 relationships.
