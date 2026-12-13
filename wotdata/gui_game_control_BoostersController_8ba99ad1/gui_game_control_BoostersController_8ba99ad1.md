# gui.game_control.BoostersController runtime API

- Module: gui.game_control.BoostersController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:59Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.game_control.BoostersController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BOOSTER_CATEGORY_TO_BONUS_CAPS", 
    "BonusCapsConst", 
    "BoosterCategory", 
    "BoostersController", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IBoostersController", 
    "IGlobalListener", 
    "IGoodiesCache", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISystemMessages", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PeriodicNotifier", 
    "PrbAction", 
    "REQ_CRITERIA", 
    "SCH_CLIENT_MSG_TYPE", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "isDevTraining", 
    "listvalues", 
    "logging", 
    "serverSettingsChangeListener", 
    "settings", 
    "time_utils", 
    "viewvalues"
  ]
}

### gui.game_control.BoostersController.BonusCapsConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BoostersController.BoosterCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.BoostersController.BoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BoostersController__hangarGuiCtrl", 
    "_BoostersController__notifyBoosterTime", 
    "_BoostersController__onServerSettingsChanged", 
    "_BoostersController__onServerSettingsUpdate", 
    "_BoostersController__processFirstExpirationsNotification", 
    "_BoostersController__processNotifications", 
    "_BoostersController__processSoonExpirationsNotification", 
    "_BoostersController__timeTillNextClanReserveTick", 
    "_BoostersController__timeTillNextPersonalReserveTick", 
    "_BoostersController__updateSettings", 
    "_stop", 
    "_update", 
    "fini", 
    "getExpirableBoosters", 
    "goodiesCache", 
    "isGameModeSupported", 
    "itemsCache", 
    "lobbyContext", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint", 
    "systemMessages", 
    "updateGameModeStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBoostersController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.BoostersController.BoostersController._BoostersController__notifyBoosterTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__processFirstExpirationsNotification

- Kind: method
- Signature: (self, accountSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__processNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__processSoonExpirationsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextClanReserveTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextPersonalReserveTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._BoostersController__updateSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.isGameModeSupported

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.selectRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.BoostersController.updateGameModeStatus

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.BoostersController"
}

### gui.game_control.BoostersController.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.BoostersController.EVENT_BUS_SCOPE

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

### gui.game_control.BoostersController.IBoostersController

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

### gui.game_control.BoostersController.IBoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

### gui.game_control.BoostersController.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

### gui.game_control.BoostersController.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

### gui.game_control.BoostersController.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

### gui.game_control.BoostersController.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IBoostersController"
}

### gui.game_control.BoostersController.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

### gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

### gui.game_control.BoostersController.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

### gui.game_control.BoostersController.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGlobalListener"
}

### gui.game_control.BoostersController.IGoodiesCache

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

### gui.game_control.BoostersController.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IGoodiesCache"
}

### gui.game_control.BoostersController.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.BoostersController.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

### gui.game_control.BoostersController.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

### gui.game_control.BoostersController.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IHangarGuiController"
}

### gui.game_control.BoostersController.IItemsCache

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

### gui.game_control.BoostersController.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.IItemsCache"
}

### gui.game_control.BoostersController.ILobbyContext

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

### gui.game_control.BoostersController.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ILobbyContext"
}

### gui.game_control.BoostersController.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BoostersController.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

### gui.game_control.BoostersController.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

### gui.game_control.BoostersController.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

### gui.game_control.BoostersController.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

### gui.game_control.BoostersController.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.ISystemMessages"
}

### gui.game_control.BoostersController.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BoostersController.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

### gui.game_control.BoostersController.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

### gui.game_control.BoostersController.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

### gui.game_control.BoostersController.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

### gui.game_control.BoostersController.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.Notifiable"
}

### gui.game_control.BoostersController.PREBATTLE_ACTION_NAME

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

### gui.game_control.BoostersController.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.BoostersController.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.PeriodicNotifier"
}

### gui.game_control.BoostersController.PrbAction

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

### gui.game_control.BoostersController.REQ_CRITERIA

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

### gui.game_control.BoostersController.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BoostersController.REQ_CRITERIA"
}

### gui.game_control.BoostersController.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BoostersController.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.BoostersController._logger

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

### gui.game_control.BoostersController.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.BoostersController.g_clientUpdateManager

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

### gui.game_control.BoostersController.isDevTraining

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.BoostersController.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.BoostersController.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.BoostersController.viewvalues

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

- gui.game_control.BoostersController.BonusCapsConst — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__notifyBoosterTime (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__onServerSettingsUpdate (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__processFirstExpirationsNotification (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__processNotifications (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__processSoonExpirationsNotification (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextClanReserveTick (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__timeTillNextPersonalReserveTick (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._BoostersController__updateSettings (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._stop (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController._update (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.fini (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.isGameModeSupported (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.onDisconnected (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.onLobbyInited (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.selectRandomBattle (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — DECLARES_METHOD → gui.game_control.BoostersController.BoostersController.updateGameModeStatus (Runtime class dictionary)
- gui.game_control.BoostersController.BoostersController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.BoostersController.BoostersController — INHERITS → skeletons.gui.game_control.IBoostersController (Runtime class __bases__)
- gui.game_control.BoostersController.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.BoostersController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.IBoostersController — DECLARES_METHOD → gui.game_control.BoostersController.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController — DECLARES_METHOD → gui.game_control.BoostersController.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController — DECLARES_METHOD → gui.game_control.BoostersController.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController — DECLARES_METHOD → gui.game_control.BoostersController.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController — DECLARES_METHOD → gui.game_control.BoostersController.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.game_control.BoostersController.IBoostersController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener — DECLARES_METHOD → gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener — DECLARES_METHOD → gui.game_control.BoostersController.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener — DECLARES_METHOD → gui.game_control.BoostersController.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener — DECLARES_METHOD → gui.game_control.BoostersController.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.BoostersController.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.clear (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.fini (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — DECLARES_METHOD → gui.game_control.BoostersController.IGoodiesCache.init (Runtime class dictionary)
- gui.game_control.BoostersController.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.game_control.BoostersController.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.BoostersController.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.BoostersController.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.BoostersController.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.BoostersController.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.BoostersController.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.BoostersController.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.BoostersController.IItemsCache — DECLARES_METHOD → gui.game_control.BoostersController.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache — DECLARES_METHOD → gui.game_control.BoostersController.IItemsCache.init (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache — DECLARES_METHOD → gui.game_control.BoostersController.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache — DECLARES_METHOD → gui.game_control.BoostersController.IItemsCache.update (Runtime class dictionary)
- gui.game_control.BoostersController.IItemsCache — DECLARES_PROPERTY → gui.game_control.BoostersController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.BoostersController.IItemsCache — DECLARES_PROPERTY → gui.game_control.BoostersController.IItemsCache.items (Runtime property descriptor)
- gui.game_control.BoostersController.IItemsCache — DECLARES_PROPERTY → gui.game_control.BoostersController.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.BoostersController.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_METHOD → gui.game_control.BoostersController.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_PROPERTY → gui.game_control.BoostersController.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.BoostersController.ILobbyContext — DECLARES_PROPERTY → gui.game_control.BoostersController.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.BoostersController.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.ISystemMessages — DECLARES_METHOD → gui.game_control.BoostersController.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages — DECLARES_METHOD → gui.game_control.BoostersController.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages — DECLARES_METHOD → gui.game_control.BoostersController.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages — DECLARES_METHOD → gui.game_control.BoostersController.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.BoostersController.ISystemMessages — DECLARES_PROPERTY → gui.game_control.BoostersController.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.BoostersController.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.Notifiable — DECLARES_METHOD → gui.game_control.BoostersController.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable — DECLARES_METHOD → gui.game_control.BoostersController.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable — DECLARES_METHOD → gui.game_control.BoostersController.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable — DECLARES_METHOD → gui.game_control.BoostersController.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable — DECLARES_METHOD → gui.game_control.BoostersController.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.BoostersController.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.PeriodicNotifier — DECLARES_METHOD → gui.game_control.BoostersController.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.BoostersController.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.BoostersController.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.BoostersController.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.BoostersController.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BoostersController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.BoostersController — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.BoostersController — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.BoostersController — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.game_control.BoostersController — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.BoostersController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.BoostersController — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.BoostersController — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:43Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 138 relationships.
