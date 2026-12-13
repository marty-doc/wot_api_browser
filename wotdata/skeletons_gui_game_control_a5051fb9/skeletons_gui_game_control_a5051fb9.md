# skeletons.gui.game_control runtime API

- Module: skeletons.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:01Z
- Symbols: 1160
- Resources: 0

## Runtime symbols

### skeletons.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "IAOGASController", 
    "IAchievements20Controller", 
    "IAchievements20EarningController", 
    "IAchievementsController", 
    "IAnonymizerController", 
    "IAwardController", 
    "IBadgesController", 
    "IBattlePassController", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "IBlueprintsConvertSaleController", 
    "IBlurController", 
    "IBlurEffect", 
    "IBoostersController", 
    "IBrowserController", 
    "IChinaController", 
    "IClanLockController", 
    "IClanNotificationController", 
    "ICollectionsSystemController", 
    "ICommendationsController", 
    "IComp7Controller", 
    "IComp7LightController", 
    "ICraftmachineController", 
    "ICrewController", 
    "IDemoAccCompletionController", 
    "IEasyTankEquipController", 
    "IEntitlementsConsumer", 
    "IEntitlementsController", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "IEventsNotificationsController", 
    "IExchangeRate", 
    "IExchangeRateWithDiscounts", 
    "IExchangeRateWithDiscountsOperations", 
    "IExchangeRatesWithDiscountsProvider", 
    "IExternalLinksController", 
    "IFadingController", 
    "IFestivityController", 
    "IFunRandomController", 
    "IGameController", 
    "IGameSessionController", 
    "IGameStateTracker", 
    "IGameWindowController", 
    "IGiftSystemController", 
    "IGraphicsOptimizationController", 
    "IHangarGuiController", 
    "IHangarLoadingController", 
    "IHangarSpaceSwitchController", 
    "IHeroTankController", 
    "IIGRController", 
    "IIngameTournamentController", 
    "IInternalLinksController", 
    "ILimitedUIController", 
    "ILiveOpsWebEventsController", 
    "ILoadoutController", 
    "ILootBoxSystemController", 
    "IManualController", 
    "IMapboxController", 
    "IMapsTrainingController", 
    "IMarathonEventsController", 
    "INotifyController", 
    "IOitAvailabilityController", 
    "IOverlayController", 
    "IPlatoonController", 
    "IPromoController", 
    "IQuestsController", 
    "IRTSBattlesController", 
    "IRankedBattlesController", 
    "IReactiveCommunicationService", 
    "IReferralProgramController", 
    "IReloginController", 
    "IRentalsController", 
    "IRestBonusController", 
    "IRestoreController", 
    "IScreenCastController", 
    "ISeasonProvider", 
    "ISeasonsController", 
    "ISeniorityAwardsController", 
    "IServerStatsController", 
    "ISoundEventChecker", 
    "ISpecialSoundCtrl", 
    "ISteamCompletionController", 
    "ITelecomRentalsNotificationController", 
    "ITradeInController", 
    "IVehicleComparisonBasket", 
    "IVehiclePlaylistsController", 
    "IVehiclePostProgressionController", 
    "IW2GTGameController", 
    "IWalletController", 
    "IWinbackController", 
    "IWotPlusController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.game_control.ARENA_BONUS_TYPE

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

### skeletons.gui.game_control.IAOGASController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onNotifyAccount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IAchievements20Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "getAchievementEditingEnabledStatus", 
    "getAchievementsTabCounter", 
    "getFirstEntryStatus", 
    "getInitialBattleCount", 
    "getMaxWtrPoints", 
    "getMedalAddedStatus", 
    "getMedalCountInfo", 
    "getPrevAchievementsList", 
    "getRatingCalculatedStatus", 
    "getRatingChangedStatus", 
    "getWtrPrevPoints", 
    "getWtrPrevPointsNotification", 
    "getWtrPrevRank", 
    "getWtrPrevSubRank", 
    "onRankDecrease", 
    "onRankIncrease", 
    "onSummaryPageVisited", 
    "onUpdate", 
    "setAchievementEditingEnabledStatus", 
    "setFirstEntryStatus", 
    "setInitialBattleCount", 
    "setMaxWtrPoints", 
    "setMedalAddedStatus", 
    "setMedalCountInfo", 
    "setPrevAchievementsList", 
    "setRatingCalculatedStatus", 
    "setRatingChangedStatus", 
    "setWtrPrevPoints", 
    "setWtrPrevPointsNotification", 
    "setWtrPrevRank", 
    "setWtrPrevSubRank", 
    "showEditAvailable", 
    "showNewSummaryEnabled", 
    "showRankedComplete", 
    "showRatingChanged", 
    "showRatingUpgrade"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IAchievements20Controller.getAchievementEditingEnabledStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getAchievementsTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getFirstEntryStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getInitialBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getMaxWtrPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getMedalAddedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getMedalCountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getPrevAchievementsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getRatingCalculatedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getRatingChangedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPointsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.onSummaryPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setAchievementEditingEnabledStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setFirstEntryStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setInitialBattleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setMaxWtrPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setMedalAddedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setMedalCountInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setPrevAchievementsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setRatingCalculatedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setRatingChangedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPointsNotification

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevSubRank

- Kind: method
- Signature: (self, subRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.showEditAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.showNewSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.showRankedComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.showRatingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20Controller.showRatingUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

### skeletons.gui.game_control.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IAchievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20EarningController"
}

### skeletons.gui.game_control.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20EarningController"
}

### skeletons.gui.game_control.IAchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IAchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController"
}

### skeletons.gui.game_control.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IAnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IAnonymizerController"
}

### skeletons.gui.game_control.IAnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IAnonymizerController"
}

### skeletons.gui.game_control.IAnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IAnonymizerController"
}

### skeletons.gui.game_control.IAnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IAnonymizerController"
}

### skeletons.gui.game_control.IAnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAnonymizerController"
}

### skeletons.gui.game_control.IAwardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IBadgesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPrefix", 
    "getSuffix", 
    "onUpdated", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IBadgesController.getPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBadgesController"
}

### skeletons.gui.game_control.IBadgesController.getSuffix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBadgesController"
}

### skeletons.gui.game_control.IBadgesController.select

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBadgesController"
}

### skeletons.gui.game_control.IBattlePassController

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

### skeletons.gui.game_control.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

### skeletons.gui.game_control.IBattleRoyaleController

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

### skeletons.gui.game_control.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController"
}

### skeletons.gui.game_control.IBlueprintsConvertSaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurController"
}

### skeletons.gui.game_control.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurController"
}

### skeletons.gui.game_control.IBlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_control.IBlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IBlurEffect"
}

### skeletons.gui.game_control.IBlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect"
}

### skeletons.gui.game_control.IBlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect"
}

### skeletons.gui.game_control.IBlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect"
}

### skeletons.gui.game_control.IBlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect"
}

### skeletons.gui.game_control.IBoostersController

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

### skeletons.gui.game_control.IBoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

### skeletons.gui.game_control.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

### skeletons.gui.game_control.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

### skeletons.gui.game_control.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

### skeletons.gui.game_control.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

### skeletons.gui.game_control.IBrowserController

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

### skeletons.gui.game_control.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

### skeletons.gui.game_control.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

### skeletons.gui.game_control.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

### skeletons.gui.game_control.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

### skeletons.gui.game_control.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

### skeletons.gui.game_control.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

### skeletons.gui.game_control.IChinaController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "showBrowser"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IChinaController.showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IChinaController"
}

### skeletons.gui.game_control.IClanLockController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onClanLockUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IClanNotificationController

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

### skeletons.gui.game_control.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IClanNotificationController"
}

### skeletons.gui.game_control.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IClanNotificationController"
}

### skeletons.gui.game_control.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IClanNotificationController"
}

### skeletons.gui.game_control.ICollectionsSystemController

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

### skeletons.gui.game_control.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

### skeletons.gui.game_control.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ICommendationsController"
}

### skeletons.gui.game_control.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ICommendationsController"
}

### skeletons.gui.game_control.IComp7Controller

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

### skeletons.gui.game_control.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller"
}

### skeletons.gui.game_control.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### skeletons.gui.game_control.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController"
}

### skeletons.gui.game_control.ICraftmachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getModuleName"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ICraftmachineController.getModuleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICraftmachineController"
}

### skeletons.gui.game_control.ICrewController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getWidgetData", 
    "onJunkStatusChanged", 
    "setWidgetData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ICrewController.getWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICrewController"
}

### skeletons.gui.game_control.ICrewController.setWidgetData

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICrewController"
}

### skeletons.gui.game_control.IDemoAccCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isDemoAccount", 
    "isDemoAccountOnce", 
    "isInDemoAccRegistration"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IDemoAccCompletionController"
}

### skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccountOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IDemoAccCompletionController"
}

### skeletons.gui.game_control.IDemoAccCompletionController.isInDemoAccRegistration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "skeletons.gui.game_control.IDemoAccCompletionController"
}

### skeletons.gui.game_control.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IEasyTankEquipController"
}

### skeletons.gui.game_control.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEasyTankEquipController"
}

### skeletons.gui.game_control.IEntitlementsConsumer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isConsumesEntitlements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_control.IEntitlementsConsumer.isConsumesEntitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IEntitlementsConsumer"
}

### skeletons.gui.game_control.IEntitlementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onCacheUpdated", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IEntitlementsController.forceUpdateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEntitlementsController.getBalanceEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEntitlementsController.getConsumedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEntitlementsController.getGrantedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEntitlementsController.isCacheInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEntitlementsController.isCodesWasFailedInLastRequest

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEntitlementsController.updateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController"
}

### skeletons.gui.game_control.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### skeletons.gui.game_control.IEventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController"
}

### skeletons.gui.game_control.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController"
}

### skeletons.gui.game_control.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController"
}

### skeletons.gui.game_control.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController"
}

### skeletons.gui.game_control.IEventsNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IEventsNotificationsController.getEventsNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventsNotificationsController"
}

### skeletons.gui.game_control.IExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "allPersonalLimitedDiscounts", 
    "defaultRate", 
    "getExchangeRateName", 
    "onUpdated", 
    "unlimitedDiscountInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_control.IExchangeRate.allPersonalLimitedDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRate"
}

### skeletons.gui.game_control.IExchangeRate.defaultRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRate"
}

### skeletons.gui.game_control.IExchangeRate.getExchangeRateName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRate"
}

### skeletons.gui.game_control.IExchangeRate.unlimitedDiscountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRate"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "bestPersonalDiscount", 
    "commonServerDiscountRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "init", 
    "isDiscountAvailable", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRate", 
    "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
  ]
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.bestPersonalDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.commonServerDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.discountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.discountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.exchangeDiscountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.isDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.unlimitedDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts"
}

### skeletons.gui.game_control.IExchangeRateWithDiscountsOperations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "calculateExchange", 
    "calculateGoldToExchange", 
    "calculateResourceToExchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateExchange

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
}

### skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateGoldToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
}

### skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateResourceToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
}

### skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider"
}

### skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider"
}

### skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider"
}

### skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider"
}

### skeletons.gui.game_control.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExternalLinksController"
}

### skeletons.gui.game_control.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExternalLinksController"
}

### skeletons.gui.game_control.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExternalLinksController"
}

### skeletons.gui.game_control.IFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFadingController"
}

### skeletons.gui.game_control.IFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFadingController"
}

### skeletons.gui.game_control.IFestivityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isEnabled", 
    "onStateChanged", 
    "serverSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IFestivityController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFestivityController"
}

### skeletons.gui.game_control.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

### skeletons.gui.game_control.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.game_control.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController"
}

### skeletons.gui.game_control.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IGameSessionController"
}

### skeletons.gui.game_control.IGameStateTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addController", 
    "onAccountShowGUI", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IGameStateTracker.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameStateTracker"
}

### skeletons.gui.game_control.IGameStateTracker.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameStateTracker"
}

### skeletons.gui.game_control.IGameStateTracker.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameStateTracker"
}

### skeletons.gui.game_control.IGameWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getUrl", 
    "getUrl", 
    "hideWindow", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IGameWindowController._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController"
}

### skeletons.gui.game_control.IGameWindowController.getUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController"
}

### skeletons.gui.game_control.IGameWindowController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController"
}

### skeletons.gui.game_control.IGameWindowController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController"
}

### skeletons.gui.game_control.IGiftSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getEventHub", 
    "getSettings", 
    "onEventHubsCreated", 
    "onEventHubsDestroyed", 
    "requestWebState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IGiftSystemController.getEventHub

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGiftSystemController"
}

### skeletons.gui.game_control.IGiftSystemController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGiftSystemController"
}

### skeletons.gui.game_control.IGiftSystemController.requestWebState

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGiftSystemController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getConfig", 
    "getEnable", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "onSettingsChanged", 
    "onUiVisibilityToggled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IGraphicsOptimizationController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IGraphicsOptimizationController.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationId, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController"
}

### skeletons.gui.game_control.IHangarGuiController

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

### skeletons.gui.game_control.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IHangarGuiController"
}

### skeletons.gui.game_control.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IHangarGuiController"
}

### skeletons.gui.game_control.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IHangarGuiController"
}

### skeletons.gui.game_control.IHangarLoadingController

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

### skeletons.gui.game_control.IHangarLoadingController.isHangarLoadedAfterLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHangarLoadingController"
}

### skeletons.gui.game_control.IHangarSpaceSwitchController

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

### skeletons.gui.game_control.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHangarSpaceSwitchController"
}

### skeletons.gui.game_control.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHangarSpaceSwitchController"
}

### skeletons.gui.game_control.IHeroTankController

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

### skeletons.gui.game_control.IHeroTankController.getCurrentFromBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IHeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController"
}

### skeletons.gui.game_control.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIGRController"
}

### skeletons.gui.game_control.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIGRController"
}

### skeletons.gui.game_control.IIngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IIngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController"
}

### skeletons.gui.game_control.IInternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getURL"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IInternalLinksController.getURL

- Kind: method
- Signature: (self, name, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IInternalLinksController"
}

### skeletons.gui.game_control.ILimitedUIController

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

### skeletons.gui.game_control.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILimitedUIController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController"
}

### skeletons.gui.game_control.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILoadoutController"
}

### skeletons.gui.game_control.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILoadoutController"
}

### skeletons.gui.game_control.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILoadoutController"
}

### skeletons.gui.game_control.ILootBoxSystemController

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

### skeletons.gui.game_control.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController"
}

### skeletons.gui.game_control.IManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IManualController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

### skeletons.gui.game_control.IManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

### skeletons.gui.game_control.IManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

### skeletons.gui.game_control.IManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

### skeletons.gui.game_control.IManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

### skeletons.gui.game_control.IManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

### skeletons.gui.game_control.IMapboxController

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

### skeletons.gui.game_control.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

### skeletons.gui.game_control.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController"
}

### skeletons.gui.game_control.IMarathonEventsController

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

### skeletons.gui.game_control.IMarathonEventsController.addMarathon

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController"
}

### skeletons.gui.game_control.INotifyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IOitAvailabilityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isOitEnabledForPreset"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IOitAvailabilityController.isOitEnabledForPreset

- Kind: method
- Signature: (self, qualityLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IOitAvailabilityController"
}

### skeletons.gui.game_control.IOverlayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IOverlayController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IOverlayController"
}

### skeletons.gui.game_control.IOverlayController.setOverlayState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IOverlayController"
}

### skeletons.gui.game_control.IOverlayController.waitShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IOverlayController"
}

### skeletons.gui.game_control.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController"
}

### skeletons.gui.game_control.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController"
}

### skeletons.gui.game_control.IQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getAllAvailableQuests", 
    "getCurrentModeQuestsForVehicle", 
    "getFirstAvailableQuest", 
    "getInventoryVehicles", 
    "getQuestForVehicle", 
    "getQuestGroups", 
    "isAnyQuestAvailable", 
    "isNewbiePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IQuestsController.getAllAvailableQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.getCurrentModeQuestsForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.getFirstAvailableQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.getInventoryVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.getQuestForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.getQuestGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.isAnyQuestAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IQuestsController.isNewbiePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

### skeletons.gui.game_control.IRTSBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IRTSBattlesController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRTSBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController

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

### skeletons.gui.game_control.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController"
}

### skeletons.gui.game_control.IReactiveCommunicationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onChannelClosed", 
    "onChannelMessage", 
    "onSubscriptionClosed", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService"
}

### skeletons.gui.game_control.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService"
}

### skeletons.gui.game_control.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService"
}

### skeletons.gui.game_control.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService"
}

### skeletons.gui.game_control.IReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService"
}

### skeletons.gui.game_control.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService"
}

### skeletons.gui.game_control.IReferralProgramController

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

### skeletons.gui.game_control.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReferralProgramController"
}

### skeletons.gui.game_control.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IReferralProgramController"
}

### skeletons.gui.game_control.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReferralProgramController"
}

### skeletons.gui.game_control.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IReferralProgramController"
}

### skeletons.gui.game_control.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReferralProgramController"
}

### skeletons.gui.game_control.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReferralProgramController"
}

### skeletons.gui.game_control.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReloginController"
}

### skeletons.gui.game_control.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IReloginController"
}

### skeletons.gui.game_control.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRentalsController"
}

### skeletons.gui.game_control.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRentalsController"
}

### skeletons.gui.game_control.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRentalsController"
}

### skeletons.gui.game_control.IRestBonusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### skeletons.gui.game_control.IRestBonusController.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.getActualXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestBonusController.restBonusQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IRestBonusController"
}

### skeletons.gui.game_control.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController"
}

### skeletons.gui.game_control.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController"
}

### skeletons.gui.game_control.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController"
}

### skeletons.gui.game_control.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController"
}

### skeletons.gui.game_control.IScreenCastController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ISeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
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
    "__builtin__.object"
  ]
}

### skeletons.gui.game_control.ISeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

### skeletons.gui.game_control.ISeasonsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime", 
    "onSeasonChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ISeasonsController.getCurrentCycleID

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController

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

### skeletons.gui.game_control.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

### skeletons.gui.game_control.IServerStatsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormattedStats", 
    "getStats", 
    "onStatsReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IServerStatsController.getFormattedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IServerStatsController"
}

### skeletons.gui.game_control.IServerStatsController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IServerStatsController"
}

### skeletons.gui.game_control.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ISoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISoundEventChecker"
}

### skeletons.gui.game_control.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISoundEventChecker"
}

### skeletons.gui.game_control.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

### skeletons.gui.game_control.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

### skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

### skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

### skeletons.gui.game_control.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

### skeletons.gui.game_control.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

### skeletons.gui.game_control.ISteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ISteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController"
}

### skeletons.gui.game_control.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController"
}

### skeletons.gui.game_control.ISteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController"
}

### skeletons.gui.game_control.ISteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController"
}

### skeletons.gui.game_control.ISteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController"
}

### skeletons.gui.game_control.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController"
}

### skeletons.gui.game_control.ITelecomRentalsNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "processSwitchNotifications"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.ITelecomRentalsNotificationController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITelecomRentalsNotificationController"
}

### skeletons.gui.game_control.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### skeletons.gui.game_control.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

### skeletons.gui.game_control.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

### skeletons.gui.game_control.IVehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController"
}

### skeletons.gui.game_control.IW2GTGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getProgress", 
    "getTips", 
    "isEnabled", 
    "isEnabledByServer", 
    "saveProgress", 
    "w2gtConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.game_control.IW2GTGameController.getProgress

- Kind: method
- Signature: (self, arenaUniqueID, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IW2GTGameController"
}

### skeletons.gui.game_control.IW2GTGameController.getTips

- Kind: method
- Signature: (self, geometryName, gameplayID, vehRole, vehLevel, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IW2GTGameController"
}

### skeletons.gui.game_control.IW2GTGameController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IW2GTGameController"
}

### skeletons.gui.game_control.IW2GTGameController.isEnabledByServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IW2GTGameController"
}

### skeletons.gui.game_control.IW2GTGameController.saveProgress

- Kind: method
- Signature: (self, arenaUniqueID, playerID, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IW2GTGameController"
}

### skeletons.gui.game_control.IW2GTGameController.w2gtConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IW2GTGameController"
}

### skeletons.gui.game_control.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### skeletons.gui.game_control.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWalletController"
}

### skeletons.gui.game_control.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWalletController"
}

### skeletons.gui.game_control.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWalletController"
}

### skeletons.gui.game_control.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWalletController"
}

### skeletons.gui.game_control.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWalletController"
}

### skeletons.gui.game_control.IWinbackController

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

### skeletons.gui.game_control.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IWinbackController"
}

### skeletons.gui.game_control.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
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

### skeletons.gui.game_control.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

### skeletons.gui.game_control.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.game_control.IAOGASController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getAchievementEditingEnabledStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getAchievementsTabCounter (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getFirstEntryStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getInitialBattleCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getMaxWtrPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getMedalAddedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getMedalCountInfo (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getPrevAchievementsList (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getRatingCalculatedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getRatingChangedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPointsNotification (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getWtrPrevRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.getWtrPrevSubRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.onSummaryPageVisited (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setAchievementEditingEnabledStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setFirstEntryStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setInitialBattleCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setMaxWtrPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setMedalAddedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setMedalCountInfo (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setPrevAchievementsList (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setRatingCalculatedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setRatingChangedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPointsNotification (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setWtrPrevRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.setWtrPrevSubRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.showEditAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.showNewSummaryEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.showRankedComplete (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.showRatingChanged (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20Controller.showRatingUpgrade (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAchievements20EarningController — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20EarningController.pause (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20EarningController — DECLARES_METHOD → skeletons.gui.game_control.IAchievements20EarningController.resume (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20EarningController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getAchievementByID (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getCurrentScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getProgress (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getShowHint (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getTotalScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — DECLARES_METHOD → skeletons.gui.game_control.IAchievementsController.setShowHint (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAnonymizerController — DECLARES_METHOD → skeletons.gui.game_control.IAnonymizerController.setAnonymized (Runtime class dictionary)
- skeletons.gui.game_control.IAnonymizerController — DECLARES_PROPERTY → skeletons.gui.game_control.IAnonymizerController.isAnonymized (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController — DECLARES_PROPERTY → skeletons.gui.game_control.IAnonymizerController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController — DECLARES_PROPERTY → skeletons.gui.game_control.IAnonymizerController.isInBattle (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController — DECLARES_PROPERTY → skeletons.gui.game_control.IAnonymizerController.isRestricted (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAwardController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBadgesController — DECLARES_METHOD → skeletons.gui.game_control.IBadgesController.getPrefix (Runtime class dictionary)
- skeletons.gui.game_control.IBadgesController — DECLARES_METHOD → skeletons.gui.game_control.IBadgesController.getSuffix (Runtime class dictionary)
- skeletons.gui.game_control.IBadgesController — DECLARES_METHOD → skeletons.gui.game_control.IBadgesController.select (Runtime class dictionary)
- skeletons.gui.game_control.IBadgesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.activateChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterIndex (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterState (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getFreePoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getLevelPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getLevelProgression (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getRewardLogic (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getRewardTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSeasonID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSeasonNum (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSingleAward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getState (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getStylesConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.hasExtra (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isBought (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isChapterActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isChapterExists (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isDisabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isExtraChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isFinalLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isHoliday (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isPaused (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isRareLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isValidBattleType (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isVisible (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.takeAllRewards (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — DECLARES_METHOD → skeletons.gui.game_control.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.fightClick (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getModeState (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getQuests (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getStats (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController — DECLARES_PROPERTY → skeletons.gui.game_control.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBlueprintsConvertSaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBlurController — DECLARES_METHOD → skeletons.gui.game_control.IBlurController.createBlur (Runtime class dictionary)
- skeletons.gui.game_control.IBlurController — DECLARES_METHOD → skeletons.gui.game_control.IBlurController.getSettingsByAlias (Runtime class dictionary)
- skeletons.gui.game_control.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBlurEffect — DECLARES_METHOD → skeletons.gui.game_control.IBlurEffect.disable (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect — DECLARES_METHOD → skeletons.gui.game_control.IBlurEffect.enable (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect — DECLARES_METHOD → skeletons.gui.game_control.IBlurEffect.fini (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect — DECLARES_METHOD → skeletons.gui.game_control.IBlurEffect.updateConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect — DECLARES_PROPERTY → skeletons.gui.game_control.IBlurEffect.config (Runtime property descriptor)
- skeletons.gui.game_control.IBlurEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IBoostersController — DECLARES_METHOD → skeletons.gui.game_control.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController — DECLARES_METHOD → skeletons.gui.game_control.IBoostersController.isGameModeSupported (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController — DECLARES_METHOD → skeletons.gui.game_control.IBoostersController.selectRandomBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController — DECLARES_METHOD → skeletons.gui.game_control.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController — DECLARES_METHOD → skeletons.gui.game_control.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBrowserController — DECLARES_METHOD → skeletons.gui.game_control.IBrowserController.addFilterHandler (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController — DECLARES_METHOD → skeletons.gui.game_control.IBrowserController.delBrowser (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController — DECLARES_METHOD → skeletons.gui.game_control.IBrowserController.getAllBrowsers (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController — DECLARES_METHOD → skeletons.gui.game_control.IBrowserController.getBrowser (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController — DECLARES_METHOD → skeletons.gui.game_control.IBrowserController.load (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController — DECLARES_METHOD → skeletons.gui.game_control.IBrowserController.removeFilterHandler (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IChinaController — DECLARES_METHOD → skeletons.gui.game_control.IChinaController.showBrowser (Runtime class dictionary)
- skeletons.gui.game_control.IChinaController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IClanLockController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IClanNotificationController — DECLARES_METHOD → skeletons.gui.game_control.IClanNotificationController.getCounters (Runtime class dictionary)
- skeletons.gui.game_control.IClanNotificationController — DECLARES_METHOD → skeletons.gui.game_control.IClanNotificationController.resetCounters (Runtime class dictionary)
- skeletons.gui.game_control.IClanNotificationController — DECLARES_METHOD → skeletons.gui.game_control.IClanNotificationController.setCounters (Runtime class dictionary)
- skeletons.gui.game_control.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getCollection (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getCollections (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_METHOD → skeletons.gui.game_control.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController — DECLARES_PROPERTY → skeletons.gui.game_control.ICollectionsSystemController.cache (Runtime property descriptor)
- skeletons.gui.game_control.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICommendationsController — DECLARES_PROPERTY → skeletons.gui.game_control.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ICommendationsController — DECLARES_PROPERTY → skeletons.gui.game_control.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getRanksConfig (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getViewData (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isModePrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isQualificationActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_METHOD → skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.activityPoints (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.banDuration (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.bans (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.battleModifiers (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.isBanned (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.isElite (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.isOffline (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.leaderboard (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.progression (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.qualificationState (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.rating (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.subModes (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isModePrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isProgressionActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_METHOD → skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7LightController.battleModifiers (Runtime property descriptor)
- skeletons.gui.game_control.IComp7LightController — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7LightController.isBanned (Runtime property descriptor)
- skeletons.gui.game_control.IComp7LightController — DECLARES_PROPERTY → skeletons.gui.game_control.IComp7LightController.isOffline (Runtime property descriptor)
- skeletons.gui.game_control.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.ICraftmachineController — DECLARES_METHOD → skeletons.gui.game_control.ICraftmachineController.getModuleName (Runtime class dictionary)
- skeletons.gui.game_control.ICraftmachineController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICrewController — DECLARES_METHOD → skeletons.gui.game_control.ICrewController.getWidgetData (Runtime class dictionary)
- skeletons.gui.game_control.ICrewController — DECLARES_METHOD → skeletons.gui.game_control.ICrewController.setWidgetData (Runtime class dictionary)
- skeletons.gui.game_control.ICrewController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IDemoAccCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccount (Runtime property descriptor)
- skeletons.gui.game_control.IDemoAccCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccountOnce (Runtime property descriptor)
- skeletons.gui.game_control.IDemoAccCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.IDemoAccCompletionController.isInDemoAccRegistration (Runtime property descriptor)
- skeletons.gui.game_control.IDemoAccCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEasyTankEquipController — DECLARES_METHOD → skeletons.gui.game_control.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- skeletons.gui.game_control.IEasyTankEquipController — DECLARES_PROPERTY → skeletons.gui.game_control.IEasyTankEquipController.config (Runtime property descriptor)
- skeletons.gui.game_control.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEntitlementsConsumer — DECLARES_PROPERTY → skeletons.gui.game_control.IEntitlementsConsumer.isConsumesEntitlements (Runtime property descriptor)
- skeletons.gui.game_control.IEntitlementsConsumer — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.forceUpdateCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.isCacheInited (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — DECLARES_METHOD → skeletons.gui.game_control.IEntitlementsController.updateCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_METHOD → skeletons.gui.game_control.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController — DECLARES_PROPERTY → skeletons.gui.game_control.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- skeletons.gui.game_control.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IEventBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IEventBattlesController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IEventBattlesController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IEventBattlesController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IEventBattlesController.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEventBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IEventsNotificationsController — DECLARES_METHOD → skeletons.gui.game_control.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- skeletons.gui.game_control.IEventsNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateExchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateGoldToExchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateResourceToExchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRateWithDiscounts.fini (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRateWithDiscounts.init (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRate (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRateWithDiscountsOperations (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRate — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRate.allPersonalLimitedDiscounts (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRate.defaultRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRate.getExchangeRateName (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate — DECLARES_PROPERTY → skeletons.gui.game_control.IExchangeRate.unlimitedDiscountInfo (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IExternalLinksController — DECLARES_METHOD → skeletons.gui.game_control.IExternalLinksController.externalAllowed (Runtime class dictionary)
- skeletons.gui.game_control.IExternalLinksController — DECLARES_METHOD → skeletons.gui.game_control.IExternalLinksController.getURL (Runtime class dictionary)
- skeletons.gui.game_control.IExternalLinksController — DECLARES_METHOD → skeletons.gui.game_control.IExternalLinksController.open (Runtime class dictionary)
- skeletons.gui.game_control.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IFadingController — DECLARES_METHOD → skeletons.gui.game_control.IFadingController.hide (Runtime class dictionary)
- skeletons.gui.game_control.IFadingController — DECLARES_METHOD → skeletons.gui.game_control.IFadingController.show (Runtime class dictionary)
- skeletons.gui.game_control.IFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IFestivityController — DECLARES_METHOD → skeletons.gui.game_control.IFestivityController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IFestivityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.getSettings (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_METHOD → skeletons.gui.game_control.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController — DECLARES_PROPERTY → skeletons.gui.game_control.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController — DECLARES_PROPERTY → skeletons.gui.game_control.IFunRandomController.notifications (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController — DECLARES_PROPERTY → skeletons.gui.game_control.IFunRandomController.progressions (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController — DECLARES_PROPERTY → skeletons.gui.game_control.IFunRandomController.subModesHolder (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController — DECLARES_PROPERTY → skeletons.gui.game_control.IFunRandomController.subModesInfo (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController — DECLARES_PROPERTY → skeletons.gui.game_control.IFunRandomController.subscription (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.fini (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.init (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onConnected (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onDisconnected (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onLobbyStarted (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onServerReplayEntering (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — DECLARES_METHOD → skeletons.gui.game_control.IGameController.onServerReplayExiting (Runtime class dictionary)
- skeletons.gui.game_control.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.getKickAtTime (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_METHOD → skeletons.gui.game_control.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.battlesCount (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.isAdult (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.isParentControlActive (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.lastBanMsg (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.sessionDuration (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — DECLARES_PROPERTY → skeletons.gui.game_control.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGameStateTracker — DECLARES_METHOD → skeletons.gui.game_control.IGameStateTracker.addController (Runtime class dictionary)
- skeletons.gui.game_control.IGameStateTracker — DECLARES_METHOD → skeletons.gui.game_control.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- skeletons.gui.game_control.IGameStateTracker — DECLARES_METHOD → skeletons.gui.game_control.IGameStateTracker.removeController (Runtime class dictionary)
- skeletons.gui.game_control.IGameStateTracker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_control.IGameWindowController._getUrl (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_control.IGameWindowController.getUrl (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_control.IGameWindowController.hideWindow (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController — DECLARES_METHOD → skeletons.gui.game_control.IGameWindowController.showWindow (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGiftSystemController — DECLARES_METHOD → skeletons.gui.game_control.IGiftSystemController.getEventHub (Runtime class dictionary)
- skeletons.gui.game_control.IGiftSystemController — DECLARES_METHOD → skeletons.gui.game_control.IGiftSystemController.getSettings (Runtime class dictionary)
- skeletons.gui.game_control.IGiftSystemController — DECLARES_METHOD → skeletons.gui.game_control.IGiftSystemController.requestWebState (Runtime class dictionary)
- skeletons.gui.game_control.IGiftSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.getEnable (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.updateConfig (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — DECLARES_METHOD → skeletons.gui.game_control.IGraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHangarGuiController — DECLARES_PROPERTY → skeletons.gui.game_control.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- skeletons.gui.game_control.IHangarGuiController — DECLARES_PROPERTY → skeletons.gui.game_control.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- skeletons.gui.game_control.IHangarGuiController — DECLARES_PROPERTY → skeletons.gui.game_control.IHangarGuiController.sfController (Runtime property descriptor)
- skeletons.gui.game_control.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHangarLoadingController — DECLARES_METHOD → skeletons.gui.game_control.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- skeletons.gui.game_control.IHangarLoadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHangarSpaceSwitchController — DECLARES_METHOD → skeletons.gui.game_control.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IHangarSpaceSwitchController — DECLARES_METHOD → skeletons.gui.game_control.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- skeletons.gui.game_control.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.setEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — DECLARES_METHOD → skeletons.gui.game_control.IHeroTankController.setInteractive (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IIGRController — DECLARES_METHOD → skeletons.gui.game_control.IIGRController.getRoomType (Runtime class dictionary)
- skeletons.gui.game_control.IIGRController — DECLARES_METHOD → skeletons.gui.game_control.IIGRController.getXPFactor (Runtime class dictionary)
- skeletons.gui.game_control.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.openShop (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — DECLARES_METHOD → skeletons.gui.game_control.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IInternalLinksController — DECLARES_METHOD → skeletons.gui.game_control.IInternalLinksController.getURL (Runtime class dictionary)
- skeletons.gui.game_control.IInternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.completeAllRules (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.completeRule (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.startObserve (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.startObserves (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.stopObserve (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_METHOD → skeletons.gui.game_control.ILimitedUIController.stopObserves (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_PROPERTY → skeletons.gui.game_control.ILimitedUIController.configVersion (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_PROPERTY → skeletons.gui.game_control.ILimitedUIController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_PROPERTY → skeletons.gui.game_control.ILimitedUIController.isInited (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_PROPERTY → skeletons.gui.game_control.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController — DECLARES_PROPERTY → skeletons.gui.game_control.ILimitedUIController.version (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_METHOD → skeletons.gui.game_control.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — DECLARES_PROPERTY → skeletons.gui.game_control.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILoadoutController — DECLARES_METHOD → skeletons.gui.game_control.ILoadoutController.clearInteractor (Runtime class dictionary)
- skeletons.gui.game_control.ILoadoutController — DECLARES_METHOD → skeletons.gui.game_control.ILoadoutController.setInteractor (Runtime class dictionary)
- skeletons.gui.game_control.ILoadoutController — DECLARES_PROPERTY → skeletons.gui.game_control.ILoadoutController.interactor (Runtime property descriptor)
- skeletons.gui.game_control.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBox (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getSetting (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.setSetting (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_METHOD → skeletons.gui.game_control.ILootBoxSystemController.useStats (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_PROPERTY → skeletons.gui.game_control.ILootBoxSystemController.eventNames (Runtime property descriptor)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_PROPERTY → skeletons.gui.game_control.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- skeletons.gui.game_control.ILootBoxSystemController — DECLARES_PROPERTY → skeletons.gui.game_control.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- skeletons.gui.game_control.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IManualController — DECLARES_METHOD → skeletons.gui.game_control.IManualController.clear (Runtime class dictionary)
- skeletons.gui.game_control.IManualController — DECLARES_METHOD → skeletons.gui.game_control.IManualController.getNewContentCount (Runtime class dictionary)
- skeletons.gui.game_control.IManualController — DECLARES_METHOD → skeletons.gui.game_control.IManualController.getView (Runtime class dictionary)
- skeletons.gui.game_control.IManualController — DECLARES_METHOD → skeletons.gui.game_control.IManualController.isActivated (Runtime class dictionary)
- skeletons.gui.game_control.IManualController — DECLARES_METHOD → skeletons.gui.game_control.IManualController.pageFilter (Runtime class dictionary)
- skeletons.gui.game_control.IManualController — DECLARES_METHOD → skeletons.gui.game_control.IManualController.show (Runtime class dictionary)
- skeletons.gui.game_control.IManualController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.addProgressionListener (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.addVisitedMap (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.getAlertBlock (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.getModeSettings (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.getProgressionData (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.isMapVisited (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.isMapboxMode (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.removeProgressionListener (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_METHOD → skeletons.gui.game_control.IMapboxController.showSurvey (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController — DECLARES_PROPERTY → skeletons.gui.game_control.IMapboxController.surveyManager (Runtime property descriptor)
- skeletons.gui.game_control.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.isValid (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.onEnter (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.onExit (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.reset (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_METHOD → skeletons.gui.game_control.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_PROPERTY → skeletons.gui.game_control.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_PROPERTY → skeletons.gui.game_control.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- skeletons.gui.game_control.IMapsTrainingController — DECLARES_PROPERTY → skeletons.gui.game_control.IMapsTrainingController.preferences (Runtime property descriptor)
- skeletons.gui.game_control.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.addMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.delMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getMarathons (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getPrefix (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getTokensData (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — DECLARES_METHOD → skeletons.gui.game_control.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.INotifyController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IOitAvailabilityController — DECLARES_METHOD → skeletons.gui.game_control.IOitAvailabilityController.isOitEnabledForPreset (Runtime class dictionary)
- skeletons.gui.game_control.IOitAvailabilityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IOverlayController — DECLARES_METHOD → skeletons.gui.game_control.IOverlayController.setOverlayState (Runtime class dictionary)
- skeletons.gui.game_control.IOverlayController — DECLARES_METHOD → skeletons.gui.game_control.IOverlayController.waitShow (Runtime class dictionary)
- skeletons.gui.game_control.IOverlayController — DECLARES_PROPERTY → skeletons.gui.game_control.IOverlayController.isActive (Runtime property descriptor)
- skeletons.gui.game_control.IOverlayController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.canStartSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.cancelSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.createPlatoon (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.destroyUI (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getChannelController (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getFunctionalState (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getPermissions (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getPopoverParams (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getPrbEntity (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getQueueType (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getSquadManStates (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isInCoolDown (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isInPlatoon (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isInQueue (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isInSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.leavePlatoon (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.setPopoverParams (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.startSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — DECLARES_METHOD → skeletons.gui.game_control.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.getPromoCount (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.isTeaserOpen (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.setNewTeaserData (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.showFieldPost (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.showPromo (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.subscribePresenter (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_METHOD → skeletons.gui.game_control.IPromoController.unsubscribePresenter (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController — DECLARES_PROPERTY → skeletons.gui.game_control.IPromoController.isPromoOpen (Runtime property descriptor)
- skeletons.gui.game_control.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.getAllAvailableQuests (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.getCurrentModeQuestsForVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.getFirstAvailableQuest (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.getInventoryVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.getQuestForVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.getQuestGroups (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.isAnyQuestAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — DECLARES_METHOD → skeletons.gui.game_control.IQuestsController.isNewbiePlayer (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRTSBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRTSBattlesController.isVisible (Runtime class dictionary)
- skeletons.gui.game_control.IRTSBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getClientShields (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getCompensation (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getDivision (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getDivisions (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isUnset (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isYearGap (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.runQuests (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — DECLARES_METHOD → skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IReactiveCommunicationService — DECLARES_METHOD → skeletons.gui.game_control.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService — DECLARES_METHOD → skeletons.gui.game_control.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService — DECLARES_METHOD → skeletons.gui.game_control.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService — DECLARES_METHOD → skeletons.gui.game_control.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService — DECLARES_METHOD → skeletons.gui.game_control.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService — DECLARES_PROPERTY → skeletons.gui.game_control.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- skeletons.gui.game_control.IReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IReferralProgramController — DECLARES_METHOD → skeletons.gui.game_control.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController — DECLARES_METHOD → skeletons.gui.game_control.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController — DECLARES_METHOD → skeletons.gui.game_control.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController — DECLARES_METHOD → skeletons.gui.game_control.IReferralProgramController.updateBubble (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController — DECLARES_PROPERTY → skeletons.gui.game_control.IReferralProgramController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IReferralProgramController — DECLARES_PROPERTY → skeletons.gui.game_control.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- skeletons.gui.game_control.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IReloginController — DECLARES_METHOD → skeletons.gui.game_control.IReloginController.doRelogin (Runtime class dictionary)
- skeletons.gui.game_control.IReloginController — DECLARES_PROPERTY → skeletons.gui.game_control.IReloginController.isActive (Runtime property descriptor)
- skeletons.gui.game_control.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRentalsController — DECLARES_METHOD → skeletons.gui.game_control.IRentalsController.filterRentPackages (Runtime class dictionary)
- skeletons.gui.game_control.IRentalsController — DECLARES_METHOD → skeletons.gui.game_control.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- skeletons.gui.game_control.IRentalsController — DECLARES_METHOD → skeletons.gui.game_control.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- skeletons.gui.game_control.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRestBonusController — DECLARES_METHOD → skeletons.gui.game_control.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController — DECLARES_METHOD → skeletons.gui.game_control.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController — DECLARES_METHOD → skeletons.gui.game_control.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController — DECLARES_METHOD → skeletons.gui.game_control.IRestBonusController.getXpFactor (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController — DECLARES_METHOD → skeletons.gui.game_control.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController — DECLARES_METHOD → skeletons.gui.game_control.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController — DECLARES_PROPERTY → skeletons.gui.game_control.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- skeletons.gui.game_control.IRestBonusController — DECLARES_PROPERTY → skeletons.gui.game_control.IRestBonusController.restBonusQuests (Runtime property descriptor)
- skeletons.gui.game_control.IRestBonusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRestoreController — DECLARES_METHOD → skeletons.gui.game_control.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController — DECLARES_METHOD → skeletons.gui.game_control.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController — DECLARES_METHOD → skeletons.gui.game_control.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController — DECLARES_METHOD → skeletons.gui.game_control.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IScreenCastController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getModeSettings (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getNextSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.getTimer (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.isNotSet (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — DECLARES_METHOD → skeletons.gui.game_control.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.getSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.hasAnySeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.isSeasonActive (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — DECLARES_METHOD → skeletons.gui.game_control.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_METHOD → skeletons.gui.game_control.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.config (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — DECLARES_PROPERTY → skeletons.gui.game_control.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IServerStatsController — DECLARES_METHOD → skeletons.gui.game_control.IServerStatsController.getFormattedStats (Runtime class dictionary)
- skeletons.gui.game_control.IServerStatsController — DECLARES_METHOD → skeletons.gui.game_control.IServerStatsController.getStats (Runtime class dictionary)
- skeletons.gui.game_control.IServerStatsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISoundEventChecker — DECLARES_METHOD → skeletons.gui.game_control.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- skeletons.gui.game_control.ISoundEventChecker — DECLARES_METHOD → skeletons.gui.game_control.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- skeletons.gui.game_control.ISoundEventChecker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISpecialSoundCtrl — DECLARES_METHOD → skeletons.gui.game_control.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl — DECLARES_METHOD → skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl — DECLARES_METHOD → skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl — DECLARES_METHOD → skeletons.gui.game_control.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl — DECLARES_PROPERTY → skeletons.gui.game_control.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- skeletons.gui.game_control.ISpecialSoundCtrl — DECLARES_PROPERTY → skeletons.gui.game_control.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- skeletons.gui.game_control.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISteamCompletionController — DECLARES_METHOD → skeletons.gui.game_control.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- skeletons.gui.game_control.ISteamCompletionController — DECLARES_METHOD → skeletons.gui.game_control.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- skeletons.gui.game_control.ISteamCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController — DECLARES_PROPERTY → skeletons.gui.game_control.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ITelecomRentalsNotificationController — DECLARES_METHOD → skeletons.gui.game_control.ITelecomRentalsNotificationController.processSwitchNotifications (Runtime class dictionary)
- skeletons.gui.game_control.ITelecomRentalsNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getExpirationTime (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getTradeInPrice (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — DECLARES_METHOD → skeletons.gui.game_control.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_METHOD → skeletons.gui.game_control.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_PROPERTY → skeletons.gui.game_control.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- skeletons.gui.game_control.IVehicleComparisonBasket — DECLARES_PROPERTY → skeletons.gui.game_control.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- skeletons.gui.game_control.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_PROPERTY → skeletons.gui.game_control.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IVehiclePlaylistsController — DECLARES_PROPERTY → skeletons.gui.game_control.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- skeletons.gui.game_control.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — DECLARES_METHOD → skeletons.gui.game_control.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IW2GTGameController — DECLARES_METHOD → skeletons.gui.game_control.IW2GTGameController.getProgress (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController — DECLARES_METHOD → skeletons.gui.game_control.IW2GTGameController.getTips (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController — DECLARES_METHOD → skeletons.gui.game_control.IW2GTGameController.saveProgress (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController — DECLARES_PROPERTY → skeletons.gui.game_control.IW2GTGameController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IW2GTGameController — DECLARES_PROPERTY → skeletons.gui.game_control.IW2GTGameController.isEnabledByServer (Runtime property descriptor)
- skeletons.gui.game_control.IW2GTGameController — DECLARES_PROPERTY → skeletons.gui.game_control.IW2GTGameController.w2gtConfig (Runtime property descriptor)
- skeletons.gui.game_control.IW2GTGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IWalletController — DECLARES_PROPERTY → skeletons.gui.game_control.IWalletController.componentsStatuses (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController — DECLARES_PROPERTY → skeletons.gui.game_control.IWalletController.isAvailable (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController — DECLARES_PROPERTY → skeletons.gui.game_control.IWalletController.isNotAvailable (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController — DECLARES_PROPERTY → skeletons.gui.game_control.IWalletController.isSyncing (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController — DECLARES_PROPERTY → skeletons.gui.game_control.IWalletController.status (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.getQuestIdx (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.getQuestType (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isFinished (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isModeAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isPromoEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.isWinbackQuest (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_METHOD → skeletons.gui.game_control.IWinbackController.parseOfferToken (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController — DECLARES_PROPERTY → skeletons.gui.game_control.IWinbackController.winbackConfig (Runtime property descriptor)
- skeletons.gui.game_control.IWinbackController — DECLARES_PROPERTY → skeletons.gui.game_control.IWinbackController.winbackPromoURL (Runtime property descriptor)
- skeletons.gui.game_control.IWinbackController — DECLARES_PROPERTY → skeletons.gui.game_control.IWinbackController.winbackQuests (Runtime property descriptor)
- skeletons.gui.game_control.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getExpiryTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getGoldReserve (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getStartTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getState (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getTier (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.hasSubscription (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — DECLARES_METHOD → skeletons.gui.game_control.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:01Z | runtime_introspection | Read-only REPL inventory: 1160 symbols and 1167 relationships.
