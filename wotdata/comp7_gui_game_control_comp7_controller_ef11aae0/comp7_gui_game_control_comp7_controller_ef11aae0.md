# comp7.gui.game_control.comp7_controller runtime API

- Module: comp7.gui.game_control.comp7_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:30Z
- Symbols: 702
- Resources: 0

## Runtime symbols

### comp7.gui.game_control.comp7_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BATTLE_CTRL_ID", 
    "COMP7_SCENE", 
    "CacheStatus", 
    "CallbackDelayer", 
    "Comp7Controller", 
    "Comp7LeaderBoard", 
    "Comp7PlayerProgression", 
    "Comp7QualificationState", 
    "Comp7ServerSettings", 
    "Configs", 
    "DisjointSet", 
    "EVENT_BUS_SCOPE", 
    "EntitlementsCache", 
    "Event", 
    "EventManager", 
    "FUNCTIONAL_FLAG", 
    "IBattleSessionProvider", 
    "IComp7Controller", 
    "IEventBoardController", 
    "IGlobalListener", 
    "IHangarLoadingController", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "LobbyHeaderMenuEvent", 
    "Notifiable", 
    "ONE_SECOND", 
    "PRE_QUEUE_RESTRICTION", 
    "QUEUE_TYPE", 
    "REQ_CRITERIA", 
    "RESTRICTION_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "SEASON_POINTS_ENTITLEMENTS", 
    "SeasonProvider", 
    "SelectDistinctFilter", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "ValidationResult", 
    "Vehicle", 
    "VehicleActionsValidator", 
    "_LeaderboardDataProvider", 
    "_ProgressionDataProvider", 
    "_logger", 
    "absolute_import", 
    "activityPointsEntNameBySeasonNumber", 
    "adisp", 
    "comp7_events", 
    "dependency", 
    "eliteRankEntNameBySeasonNumber", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_playerEvents", 
    "getRankById", 
    "getServerUTCTime", 
    "getTimeDeltaFromNow", 
    "isSeasonStatisticsShouldBeShown", 
    "itertools", 
    "logging", 
    "lrange", 
    "maxRankEntNameBySeasonNumber", 
    "namedtuple", 
    "prb_getters", 
    "qualificationTokenBySeasonNumber", 
    "ratingEntNameBySeasonNumber", 
    "time", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### comp7.gui.game_control.comp7_controller.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.game_control.comp7_controller.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.game_control.comp7_controller.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.game_control.comp7_controller.COMP7_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.game_control.comp7_controller.CacheStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.CallbackDelayer"
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.CallbackDelayer"
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.CallbackDelayer"
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.CallbackDelayer"
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.CallbackDelayer"
}

### comp7.gui.game_control.comp7_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.CallbackDelayer"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "_Comp7Controller__SEASON_ENTITLEMENT_NAME_FACTORIES", 
    "_Comp7Controller__STATS_SEASONS_KEYS", 
    "_Comp7Controller__applyEquipmentOverrides", 
    "_Comp7Controller__battleSessionProvider", 
    "_Comp7Controller__clearEquipmentOverrides", 
    "_Comp7Controller__comp7Criteria", 
    "_Comp7Controller__filterEnabledVehiclesCriteria", 
    "_Comp7Controller__getActivityPointsForSeason", 
    "_Comp7Controller__getActualEntitlements", 
    "_Comp7Controller__getComp7Stats", 
    "_Comp7Controller__getEntitlementCount", 
    "_Comp7Controller__hangarLoadingController", 
    "_Comp7Controller__isRanksConfigAvailable", 
    "_Comp7Controller__itemsCache", 
    "_Comp7Controller__onCheckSceneChange", 
    "_Comp7Controller__onEntitlementsCacheUpdated", 
    "_Comp7Controller__onEntitlementsChanged", 
    "_Comp7Controller__onHangarLoadedAfterLogin", 
    "_Comp7Controller__onItemsSyncCompleted", 
    "_Comp7Controller__onOfflineStatusChanged", 
    "_Comp7Controller__onPrbDispatcherCreated", 
    "_Comp7Controller__onQualificationBattlesChanged", 
    "_Comp7Controller__onQualificationStateChanged", 
    "_Comp7Controller__onRestrictionsChanged", 
    "_Comp7Controller__onServerSettingsChanged", 
    "_Comp7Controller__resetTimer", 
    "_Comp7Controller__roleEquipments", 
    "_Comp7Controller__spaceSwitchController", 
    "_Comp7Controller__timerTick", 
    "_Comp7Controller__timerUpdate", 
    "_Comp7Controller__updateArenaBans", 
    "_Comp7Controller__updateGeneralPlayerInfo", 
    "_Comp7Controller__updateMainConfig", 
    "_Comp7Controller__updateOfflineStatus", 
    "_Comp7Controller__updatePrebattleControls", 
    "_Comp7Controller__updateQualificationBattles", 
    "_Comp7Controller__updateQualificationState", 
    "_Comp7Controller__updateRank", 
    "_Comp7Controller__updateVehicleBanData", 
    "_Comp7Controller__updateVehicleCopiesInfo", 
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "fini", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getModeSettings", 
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
    "init", 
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
    "isRandomPrbActive", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onPrbEntitySwitched", 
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
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IComp7Controller", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__applyEquipmentOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__clearEquipmentOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__comp7Criteria

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__filterEnabledVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getActivityPointsForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getActualEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getComp7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getEntitlementCount

- Kind: method
- Signature: (self, entitlementName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__isRanksConfigAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onCheckSceneChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onEntitlementsCacheUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onEntitlementsChanged

- Kind: method
- Signature: (self, entitlements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onHangarLoadedAfterLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onOfflineStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onPrbDispatcherCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onQualificationBattlesChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onQualificationStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onRestrictionsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__roleEquipments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__timerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateArenaBans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateGeneralPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateMainConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateOfflineStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updatePrebattleControls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateQualificationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateVehicleBanData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateVehicleCopiesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7Controller"
}

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EXPECTED_FIELDS_META", 
    "_Comp7LeaderBoard__CUSTOM_EXPECTED_FIELDS_META", 
    "getLastEliteUserPosition", 
    "getLastEliteUserRating", 
    "getRecordsCount", 
    "setData"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.LeaderBoard"
  ]
}

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getRecordsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

### comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.setData

- Kind: method
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7LeaderBoard"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Comp7PlayerProgression__getBusinessDate", 
    "_Comp7PlayerProgression__isPrimeHourBefore", 
    "_DAYS_FIELD", 
    "_EXPECTED_DAY_FIELDS", 
    "_EXPECTED_META_FIELDS", 
    "_EXPECTED_ROOT_FIELDS", 
    "_EXPECTED_VEHICLE_FIELDS", 
    "_META_FIELD", 
    "_comp7Ctrl", 
    "_isDataStructureValid", 
    "_itemsCache", 
    "aggregatedDailyData", 
    "allDaysData", 
    "getSeasonStats", 
    "getTop3SeasonVehicles", 
    "getVehicleSeasonStats", 
    "lastUpdateTime", 
    "todayIndex"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.IPlayerProgression"
  ]
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate

- Kind: method
- Signature: (self, dt, ranksConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore

- Kind: method
- Signature: (self, hour)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._isDataStructureValid

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.aggregatedDailyData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.allDaysData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getSeasonStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getTop3SeasonVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getVehicleSeasonStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.lastUpdateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.todayIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7PlayerProgression"
}

### comp7.gui.game_control.comp7_controller.Comp7QualificationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPLETED", 
    "FINALIZING", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "WAITING_BATTLE_RESULTS", 
    "isBattleAllowed", 
    "isCalculationQualificationRating", 
    "isQualificationActive", 
    "isResultsProcessing", 
    "isUnitAllowed", 
    "states"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isBattleAllowed

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isCalculationQualificationRating

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isQualificationActive

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isResultsProcessing

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

### comp7.gui.game_control.comp7_controller.Comp7QualificationState.isUnitAllowed

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7QualificationState"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_Comp7ServerSettings__lobbyContext", 
    "_Comp7ServerSettings__onServerSettingsChanged", 
    "_Comp7ServerSettings__setInitValues", 
    "_Comp7ServerSettings__update", 
    "_Comp7ServerSettings__updateComp7", 
    "_Comp7ServerSettings__updateComp7PrestigeRanks", 
    "_Comp7ServerSettings__updateComp7Rewards", 
    "comp7Config", 
    "comp7RanksConfig", 
    "comp7RewardsConfig", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__setInitValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7Config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7RanksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7RewardsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Comp7ServerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Comp7ServerSettings"
}

### comp7.gui.game_control.comp7_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_CONFIG", 
    "COMP7_RANKS_CONFIG", 
    "COMP7_REWARDS_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.game_control.comp7_controller.DisjointSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "add", 
    "clear", 
    "fromIterables", 
    "getRoot", 
    "getSubset", 
    "inSameSubset", 
    "nsubsets", 
    "subsets", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.DisjointSet.add

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.fromIterables

- Kind: method
- Signature: (cls, iterables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.getRoot

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.getSubset

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.inSameSubset

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.nsubsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.subsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.DisjointSet.union

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.DisjointSet"
}

### comp7.gui.game_control.comp7_controller.EVENT_BUS_SCOPE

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

### comp7.gui.game_control.comp7_controller.EntitlementsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EntitlementsCache__clearCache", 
    "_EntitlementsCache__comp7Controller", 
    "_EntitlementsCache__getCacheConfig", 
    "_EntitlementsCache__getCacheEntitlements", 
    "_EntitlementsCache__getCacheTTL", 
    "_EntitlementsCache__getCacheTimestamp", 
    "_EntitlementsCache__getExpiryTime", 
    "_EntitlementsCache__getPlayerEntitlements", 
    "_EntitlementsCache__isExpired", 
    "_EntitlementsCache__setStatus", 
    "_EntitlementsCache__shouldBeUpdated", 
    "clear", 
    "getEntitlementCount", 
    "reset", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheTTL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getPlayerEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__shouldBeUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache.getEntitlementCount

- Kind: method
- Signature: (self, entitlementName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EntitlementsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EntitlementsCache"
}

### comp7.gui.game_control.comp7_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EventManager"
}

### comp7.gui.game_control.comp7_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.EventManager"
}

### comp7.gui.game_control.comp7_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.EventManager"
}

### comp7.gui.game_control.comp7_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IBattleSessionProvider"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller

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

### comp7.gui.game_control.comp7_controller.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IEventBoardController"
}

### comp7.gui.game_control.comp7_controller.IGlobalListener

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

### comp7.gui.game_control.comp7_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IGlobalListener"
}

### comp7.gui.game_control.comp7_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IGlobalListener"
}

### comp7.gui.game_control.comp7_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IGlobalListener"
}

### comp7.gui.game_control.comp7_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IGlobalListener"
}

### comp7.gui.game_control.comp7_controller.IHangarLoadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.game_control.comp7_controller.IHangarLoadingController.isHangarLoadedAfterLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IHangarLoadingController"
}

### comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController"
}

### comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController"
}

### comp7.gui.game_control.comp7_controller.IItemsCache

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

### comp7.gui.game_control.comp7_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_controller.LobbyHeaderMenuEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "UPDATE_PREBATTLE_CONTROLS"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### comp7.gui.game_control.comp7_controller.Notifiable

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

### comp7.gui.game_control.comp7_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Notifiable"
}

### comp7.gui.game_control.comp7_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Notifiable"
}

### comp7.gui.game_control.comp7_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Notifiable"
}

### comp7.gui.game_control.comp7_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Notifiable"
}

### comp7.gui.game_control.comp7_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Notifiable"
}

### comp7.gui.game_control.comp7_controller.ONE_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.game_control.comp7_controller.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA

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

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.REQ_CRITERIA"
}

### comp7.gui.game_control.comp7_controller.RESTRICTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_BAN", 
    "BAN", 
    "CHAT_BAN", 
    "CLAN", 
    "MINORS_RESTRICTION", 
    "NONE", 
    "RANGE"
  ], 
  "bases": []
}

### comp7.gui.game_control.comp7_controller.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SeasonProvider"
}

### comp7.gui.game_control.comp7_controller.SelectDistinctFilter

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

### comp7.gui.game_control.comp7_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### comp7.gui.game_control.comp7_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.SimpleNotifier"
}

### comp7.gui.game_control.comp7_controller.TimerNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### comp7.gui.game_control.comp7_controller.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.TimerNotifier"
}

### comp7.gui.game_control.comp7_controller.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.game_control.comp7_controller.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.ValidationResult"
}

### comp7.gui.game_control.comp7_controller.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.ValidationResult"
}

### comp7.gui.game_control.comp7_controller.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.ValidationResult"
}

### comp7.gui.game_control.comp7_controller.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.ValidationResult"
}

### comp7.gui.game_control.comp7_controller.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.ValidationResult"
}

### comp7.gui.game_control.comp7_controller.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.ValidationResult"
}

### comp7.gui.game_control.comp7_controller.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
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

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller.Vehicle"
}

### comp7.gui.game_control.comp7_controller.VehicleActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "validateVehicle", 
    "validateVehicleBool"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller.VehicleActionsValidator.validateVehicle

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.VehicleActionsValidator"
}

### comp7.gui.game_control.comp7_controller.VehicleActionsValidator.validateVehicleBool

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller.VehicleActionsValidator"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_LeaderboardDataProvider__EVENT_ID", 
    "_LeaderboardDataProvider__FIRST_PAGE_ID", 
    "_LeaderboardDataProvider__LEADERBOARD_ID", 
    "_LeaderboardDataProvider__MASTER_RANK_ID", 
    "_LeaderboardDataProvider__clearCache", 
    "_LeaderboardDataProvider__comp7Controller", 
    "_LeaderboardDataProvider__eventsController", 
    "_LeaderboardDataProvider__getPagesToLoad", 
    "_LeaderboardDataProvider__getRanges", 
    "_LeaderboardDataProvider__getRanksConfig", 
    "_LeaderboardDataProvider__invalidateMetaData", 
    "_LeaderboardDataProvider__loadPageSize", 
    "_LeaderboardDataProvider__requestPages", 
    "_OwnData", 
    "flushTableRecords", 
    "getEliteRankPercent", 
    "getLastElitePosition", 
    "getLastEliteRating", 
    "getLastUpdateTime", 
    "getMinimumPointsNeeded", 
    "getOwnData", 
    "getRecordsCount", 
    "getTableRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getPagesToLoad

- Kind: method
- Signature: (self, pageIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getRanges

- Kind: method
- Signature: (limit, offset, pageSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__invalidateMetaData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__loadPageSize

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__requestPages

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.flushTableRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getEliteRankPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastElitePosition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastEliteRating

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastUpdateTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getMinimumPointsNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getOwnData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getRecordsCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getTableRecords

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._LeaderboardDataProvider"
}

### comp7.gui.game_control.comp7_controller._ProgressionDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProgressionDataProvider__EVENT_ID", 
    "_ProgressionDataProvider__LEADERBOARD_ID", 
    "_ProgressionDataProvider__comp7Controller", 
    "_ProgressionDataProvider__eventsController", 
    "_fetchProgression", 
    "lastUpdatedTimestamp", 
    "playerProgression", 
    "requestUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_controller._ProgressionDataProvider._fetchProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._ProgressionDataProvider"
}

### comp7.gui.game_control.comp7_controller._ProgressionDataProvider.lastUpdatedTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller._ProgressionDataProvider"
}

### comp7.gui.game_control.comp7_controller._ProgressionDataProvider.playerProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_controller._ProgressionDataProvider"
}

### comp7.gui.game_control.comp7_controller._ProgressionDataProvider.requestUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_controller._ProgressionDataProvider"
}

### comp7.gui.game_control.comp7_controller._logger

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

### comp7.gui.game_control.comp7_controller.activityPointsEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.eliteRankEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.g_clientUpdateManager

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

### comp7.gui.game_control.comp7_controller.g_playerEvents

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

### comp7.gui.game_control.comp7_controller.getRankById

- Kind: function
- Signature: (rankId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.getTimeDeltaFromNow

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.isSeasonStatisticsShouldBeShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.maxRankEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.qualificationTokenBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.ratingEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.game_control.comp7_controller.viewvalues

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

- comp7.gui.game_control.comp7_controller.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.CacheStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__applyEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__clearEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__comp7Criteria (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__filterEnabledVehiclesCriteria (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getActivityPointsForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getActualEntitlements (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getComp7Stats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__getEntitlementCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__isRanksConfigAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onCheckSceneChange (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onEntitlementsCacheUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onEntitlementsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onHangarLoadedAfterLogin (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onItemsSyncCompleted (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onOfflineStatusChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onPrbDispatcherCreated (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onQualificationBattlesChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onQualificationStateChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onRestrictionsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__resetTimer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__timerTick (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__timerUpdate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateArenaBans (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateGeneralPlayerInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateMainConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateOfflineStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updatePrebattleControls (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateQualificationBattles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateQualificationState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateRank (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateVehicleBanData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__updateVehicleCopiesInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getModeSettings (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isRandomPrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.onAccountBecomeNonPlayer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.onAccountBecomePlayer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.onAvatarBecomePlayer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.onConnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller._Comp7Controller__roleEquipments (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7Controller — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7Controller — INHERITS → skeletons.gui.game_control.IComp7Controller (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserPosition (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getLastEliteUserRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.getRecordsCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7LeaderBoard.setData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7LeaderBoard — INHERITS → gui.event_boards.event_boards_items.LeaderBoard (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression._isDataStructureValid (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getSeasonStats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getTop3SeasonVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.getVehicleSeasonStats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.aggregatedDailyData (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.allDaysData (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.lastUpdateTime (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7PlayerProgression.todayIndex (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7PlayerProgression — INHERITS → gui.event_boards.event_boards_items.IPlayerProgression (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7QualificationState.isBattleAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7QualificationState.isCalculationQualificationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7QualificationState.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7QualificationState.isResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7QualificationState.isUnitAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7QualificationState — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__setInitValues (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__update (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7 (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Comp7ServerSettings.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7Config (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7RanksConfig (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Comp7ServerSettings.comp7RewardsConfig (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Comp7ServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.add (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.fromIterables (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.getRoot (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.getSubset (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.inSameSubset (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.DisjointSet.union (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.DisjointSet.nsubsets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.DisjointSet — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.DisjointSet.subsets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.DisjointSet — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__clearCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheEntitlements (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheTTL (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getCacheTimestamp (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getExpiryTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__getPlayerEntitlements (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__isExpired (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__setStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache._EntitlementsCache__shouldBeUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache.getEntitlementCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache.reset (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EntitlementsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EntitlementsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.EventManager — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EventManager.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EventManager — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.EventManager.register (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.EventManager — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.EventManager.hasAnyListener (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.start (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.cleanEventsData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getHangarFlag (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getLeaderboard (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.hasEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.joinEvent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.leaveEvent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IHangarLoadingController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IHangarLoadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IItemsCache.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.IItemsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IItemsCache.items (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IItemsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.LobbyHeaderMenuEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Notifiable — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Notifiable.addNotificator (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Notifiable.addNotificators (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Notifiable.clearNotification (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Notifiable.startNotification (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Notifiable.stopNotification (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._createSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._getHostList (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.getTimer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.SelectDistinctFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.SimpleNotifier — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.TimerNotifier — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.ValidationResult — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.ValidationResult._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.ValidationResult — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.ValidationResult._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.ValidationResult — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.ValidationResult._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.ValidationResult — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.ValidationResult.ctx (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.ValidationResult — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.ValidationResult.isValid (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.ValidationResult — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.ValidationResult.restriction (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.VehicleActionsValidator — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.VehicleActionsValidator.validateVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.VehicleActionsValidator — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.VehicleActionsValidator.validateVehicleBool (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.VehicleActionsValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__createModules (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._buildCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._calcSellPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._compare (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._getDescriptor (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._getShortInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._mayPurchase (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._parseCompDescr (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._parserOptDevs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle._sortByType (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.calcCrewBonuses (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.checkUndamagedState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.clearCustomState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.clearPostProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.copyCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.createAppliedOutfits (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getAnchors (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getBonusCamo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getCustomState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerTag (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getExtraIconInfo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getGUIEmblemID (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getMechanics (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getNewC11nItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getOutfitComponent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getPerfectCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getRentPackage (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getShopIcon (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getSimilarCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescr (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasBonusCamo (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasDisclaimer (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasLimitedRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasLockMode (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.hasStyle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.initCrew (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.installPostProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.installPostProgressionItem (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquipFull (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoadFull (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isCustomStateSet (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isGroupReady (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isPreviewAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isRecentlyRestored (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isRestoreAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isRestorePossible (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotExists (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isRotationApplied (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.mayPurchase (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.mayRent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.mayRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.postProgressionAvailability (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.setCustomOutfit (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.setCustomState (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_METHOD → comp7.gui.game_control.comp7_controller.Vehicle.setOutfits (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.activeInNationGroup (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.ammoMaxSize (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.ammoMinSize (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.battleAbilities (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.battleBoosters (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.bonuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.buyPrices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.canNotBeSold (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.canSell (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.canTradeIn (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.canTradeOff (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.chassis (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.clanLock (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.compactDescr (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.consumables (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.crew (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.crewIndices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.currentSeasonRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.dailyXPFactor (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.discountPercentage (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.engine (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.fuelTank (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.fullDescription (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.groupIDs (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.gun (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasBattleTurrets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasConsumables (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasCrew (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasModulesToSelect (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasNationGroup (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasOptionalDevices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasRentPackages (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasShells (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.hasTurrets (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.health (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.icon (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.iconContour (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.iconSmall (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.iconUnique (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.iconUniqueLight (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.invID (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAlive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAmmoEmpty (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAmmoFull (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAutoEquip (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAutoLoad (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAutoRentStyle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAutoRepair (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAutoReturn (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isAwaitingBattle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isBroken (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isCollectible (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isCrewFull (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isCrewHidden (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isCrewLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isDisabled (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isDisabledForBuy (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isEarnCrystals (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isEquipmentLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isEvent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isExternalRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isFavorite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isFreeExchange (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isFreeXpReserve (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isFullyElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isInBattle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isInPrebattle (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isInUnit (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isModeHidden (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isObserver (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isOutfitLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionActive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isPostProgressionExists (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isPremium (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isPremiumIGR (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isPurchased (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isReadyToFight (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isRentAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isRentPromotion (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isRentable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isRented (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isRoleSlotActive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isScout (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isSeasonRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isSecret (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isSelected (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isSpecial (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isStorageHidden (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isTelecom (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isTelecomDealOver (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isTelecomRent (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isTradeInAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isUnique (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isUnrecoverable (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isWheeledTech (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isWotPlus (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.isXPToTman (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.lastCrew (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.level (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.lock (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.longUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.maxRentDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.minRentDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.minRentPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.miscAttrs (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.modelState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.modules (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.name (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.optDevices (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.outfits (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.postProgression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.radio (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentCompensation (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryState (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentExpiryTime (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentLeftBattles (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentLeftTime (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentLeftWins (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentPackages (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentalIsActive (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rentalIsOver (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.repairCost (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.restorePrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.role (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.roleActions (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.roleActionsLabels (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.roleLabel (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupIdx (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.rotationGroupNum (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.searchableShortUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.searchableUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.settings (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.setupLayouts (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.shells (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.shortUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.tags (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.turret (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.type (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.typeBigIconResource (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.typeDescr (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.typeOfLockingArena (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.typeUserName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.unlockedBy (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.userName (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller.Vehicle.xp (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__clearCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getPagesToLoad (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getRanges (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__invalidateMetaData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__loadPageSize (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider._LeaderboardDataProvider__requestPages (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.flushTableRecords (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getEliteRankPercent (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastElitePosition (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastEliteRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getLastUpdateTime (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getMinimumPointsNeeded (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getOwnData (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getRecordsCount (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._LeaderboardDataProvider.getTableRecords (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._LeaderboardDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._ProgressionDataProvider._fetchProgression (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_controller._ProgressionDataProvider.requestUpdate (Runtime class dictionary)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller._ProgressionDataProvider.lastUpdatedTimestamp (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_controller._ProgressionDataProvider.playerProgression (Runtime property descriptor)
- comp7.gui.game_control.comp7_controller._ProgressionDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.comp7_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7.gui.game_control.comp7_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.gui.game_control.comp7_controller — IMPORTS → Event (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → adisp (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → items.vehicles (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → itertools (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → time (Runtime module namespace reference)
- comp7.gui.game_control.comp7_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:39Z | runtime_introspection | Read-only REPL inventory: 702 symbols and 702 relationships.
- 2026-12-13T12:15:30Z | runtime_introspection | Read-only REPL inventory: 702 symbols and 702 relationships.
