# skeletons.gui.game_control runtime API

- Module: skeletons.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:25Z
- Symbols: 1160
- Resources: 0

## Runtime symbols

### skeletons.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 94, 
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
  "attribute_count": 56, 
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
  "attribute_count": 1, 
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
  "attribute_count": 36, 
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
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getAchievementsTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getFirstEntryStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getInitialBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getMaxWtrPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getMedalAddedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getMedalCountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getPrevAchievementsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getRatingCalculatedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getRatingChangedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPointsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.onSummaryPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setAchievementEditingEnabledStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setFirstEntryStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setInitialBattleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setMaxWtrPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setMedalAddedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setMedalCountInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setPrevAchievementsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setRatingCalculatedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setRatingChangedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPointsNotification

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevSubRank

- Kind: method
- Signature: (self, subRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.showEditAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.showNewSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.showRankedComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.showRatingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20Controller.showRatingUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.game_control.IAnonymizerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IAwardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.game_control.IBadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBadgesController.getSuffix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBadgesController.select

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBadgesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattlePassController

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

### skeletons.gui.game_control.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattlePassController", 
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

### skeletons.gui.game_control.IBattleRoyaleController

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

### skeletons.gui.game_control.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleController", 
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

### skeletons.gui.game_control.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChangingToBattleRoyaleHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "participants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBlueprintsConvertSaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "skeletons.gui.game_control.IBlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBlurEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "skeletons.gui.game_control.IBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IBrowserController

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

### skeletons.gui.game_control.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController", 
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

### skeletons.gui.game_control.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController", 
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

### skeletons.gui.game_control.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController", 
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

### skeletons.gui.game_control.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController", 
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

### skeletons.gui.game_control.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController", 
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

### skeletons.gui.game_control.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IBrowserController", 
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

### skeletons.gui.game_control.IChinaController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "skeletons.gui.game_control.IChinaController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IClanLockController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IClanNotificationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aliases"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IClanNotificationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IClanNotificationController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "count", 
      "isIncrement"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ICollectionsSystemController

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
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController", 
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

### skeletons.gui.game_control.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 73, 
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ICraftmachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "skeletons.gui.game_control.ICraftmachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ICrewController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.ICrewController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ICrewController.setWidgetData

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ICrewController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IDemoAccCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IEasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsConsumer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "attribute_count": 8, 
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
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsController.getBalanceEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsController.getConsumedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsController.getGrantedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsController.isCacheInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsController.isCodesWasFailedInLastRequest

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEntitlementsController.updateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEntitlementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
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
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "skeletons.gui.game_control.IEventBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IEventBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IEventsNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.IEventsNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 10, 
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
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExchangeRateWithDiscounts.isDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateGoldToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateResourceToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExternalLinksController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "params", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.IFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFestivityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IFestivityController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "desiredSubModeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 11, 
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
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameStateTracker.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameStateTracker.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.game_control.IGameWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameWindowController.getUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameWindowController.hideWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGameWindowController.showWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGameWindowController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "invokedFrom"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGiftSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "skeletons.gui.game_control.IGiftSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGiftSystemController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGiftSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGiftSystemController.requestWebState

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGiftSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optimizationId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IGraphicsOptimizationController.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationId, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "optimizationId", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.IHangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.game_control.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "debugTankCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IHeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IHeroTankController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentType", 
      "overrideOnBackCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IInternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "skeletons.gui.game_control.IInternalLinksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 20, 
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
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 8, 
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
  "owner_class": "skeletons.gui.game_control.ILoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.ILoadoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ILootBoxSystemController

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
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ILootBoxSystemController", 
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

### skeletons.gui.game_control.IManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.game_control.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pageType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lessonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapboxController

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

### skeletons.gui.game_control.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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

### skeletons.gui.game_control.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapboxController", 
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
  "attribute_count": 22, 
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
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMapsTrainingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.INotifyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 1, 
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
  "owner_class": "skeletons.gui.game_control.IOitAvailabilityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qualityLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IOverlayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.game_control.IOverlayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IOverlayController.waitShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IOverlayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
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
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.getCurrentModeQuestsForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "notCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.getFirstAvailableQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.getInventoryVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.getQuestForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.getQuestGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.isAnyQuestAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IQuestsController.isNewbiePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRTSBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "skeletons.gui.game_control.IRTSBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRankedBattlesController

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

### skeletons.gui.game_control.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRankedBattlesController", 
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

### skeletons.gui.game_control.IReactiveCommunicationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "skeletons.gui.game_control.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IReferralProgramController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.IReloginController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "onStoppedHandler", 
      "extraChainSteps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.game_control.IRentalsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRentalsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentPrices", 
      "currentRentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRentalsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "rentType", 
      "packageID", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRestBonusController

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
  "owner_class": "skeletons.gui.game_control.IRestBonusController", 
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

### skeletons.gui.game_control.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController", 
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

### skeletons.gui.game_control.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController", 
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

### skeletons.gui.game_control.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController", 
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

### skeletons.gui.game_control.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController", 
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

### skeletons.gui.game_control.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestBonusController", 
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
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.game_control.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankmenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IScreenCastController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 30, 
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
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController.getCurrentSeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController.getSeason

- Kind: method
- Signature: (self, seasonType, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonType", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController.hasAnySeason

- Kind: method
- Signature: (self, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController.isSeasonActive

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonID", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController.isSeasonCycleActive

- Kind: method
- Signature: (self, cycleID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleID", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeasonsController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeasonsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonID", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISeniorityAwardsController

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

### skeletons.gui.game_control.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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

### skeletons.gui.game_control.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController", 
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
  "attribute_count": 3, 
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
  "owner_class": "skeletons.gui.game_control.IServerStatsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IServerStatsController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IServerStatsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "skeletons.gui.game_control.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ITelecomRentalsNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "skeletons.gui.game_control.ITelecomRentalsNotificationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.ITradeInController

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

### skeletons.gui.game_control.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.ITradeInController", 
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

### skeletons.gui.game_control.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pStrData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "existingIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IW2GTGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "skeletons.gui.game_control.IW2GTGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "playerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.game_control.IW2GTGameController.getTips

- Kind: method
- Signature: (self, geometryName, gameplayID, vehRole, vehLevel, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IW2GTGameController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "geometryName", 
      "gameplayID", 
      "vehRole", 
      "vehLevel", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.game_control.IW2GTGameController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "playerID", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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

### skeletons.gui.game_control.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWinbackController", 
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

### skeletons.gui.game_control.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

### skeletons.gui.game_control.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.game_control.IWotPlusController", 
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

- 2026-12-17T13:12:25Z | runtime_introspection | Read-only REPL inventory: 1160 symbols and 1167 relationships.
