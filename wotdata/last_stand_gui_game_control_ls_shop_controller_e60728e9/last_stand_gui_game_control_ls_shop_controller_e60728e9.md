# last_stand.gui.game_control.ls_shop_controller runtime API

- Module: last_stand.gui.game_control.ls_shop_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:02Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_shop_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "Bundle", 
    "BuyBundleProcessor", 
    "Event", 
    "IEventsCache", 
    "ILSController", 
    "ILSShopController", 
    "LSShopController", 
    "Price", 
    "ProgressPointsSettings", 
    "ShopSettings", 
    "SystemMessages", 
    "TokensBonus", 
    "absolute_import", 
    "adisp_async", 
    "cmp", 
    "cmp_to_key", 
    "decorators", 
    "dependency", 
    "g_clientUpdateManager", 
    "getNonQuestBonuses", 
    "namedtuple", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.Bundle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtx"
  ], 
  "bases": [
    "last_stand.gui.game_control.ls_shop_controller.Bundle"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.Bundle.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Bundle"
}

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MSG_KEY", 
    "_BuyBundleProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache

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

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "checkIsEnoughBundles", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "isEnabled", 
    "keyBundles", 
    "onBundlesUpdated", 
    "onShopSettingsUpdated", 
    "purchaseBundle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.checkIsEnoughBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.getBundleByID

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.getProgressPointsInBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.getPurchaseCount

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.keyBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.purchaseBundle

- Kind: method
- Signature: (self, bundleID, int)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_LSShopController__handleTokensUpdate", 
    "_LSShopController__updateSettings", 
    "_getBonuses", 
    "_getBundleDescrGroupKey", 
    "_getBundleGroupID", 
    "_getBundleLimit", 
    "_getBundleOrderInGroup", 
    "_getBundleUrl", 
    "_getBundles", 
    "_getConfig", 
    "_getPrice", 
    "_initBundles", 
    "_isWebShopBundle", 
    "checkIsEnoughBundles", 
    "eventsCache", 
    "fini", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "init", 
    "isEnabled", 
    "keyBundles", 
    "lsCtrl", 
    "onLobbyStarted", 
    "purchaseBundle"
  ], 
  "bases": [
    "last_stand.skeletons.ls_shop_controller.ILSShopController"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__handleTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__updateSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBonuses

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleDescrGroupKey

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleGroupID

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleLimit

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleOrderInGroup

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleUrl

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getPrice

- Kind: method
- Signature: (self, bundleID, priceKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._initBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController._isWebShopBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.checkIsEnoughBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.getBundleByID

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.getProgressPointsInBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.getPurchaseCount

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.keyBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.LSShopController.purchaseBundle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

### last_stand.gui.game_control.ls_shop_controller.Price

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Price(currency, amount)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "currency"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.Price._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

### last_stand.gui.game_control.ls_shop_controller.Price._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Price object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

### last_stand.gui.game_control.ls_shop_controller.Price._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Price object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

### last_stand.gui.game_control.ls_shop_controller.Price.amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

### last_stand.gui.game_control.ls_shop_controller.Price.currency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

### last_stand.gui.game_control.ls_shop_controller.ProgressPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.ShopSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PURCHASED_SUFFIX", 
    "SHOP_BUNDLE_PREFFIX", 
    "TOKEN_TTL", 
    "WG_MONEY_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

### last_stand.gui.game_control.ls_shop_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.cmp_to_key

- Kind: function
- Signature: (mycmp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.g_clientUpdateManager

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

### last_stand.gui.game_control.ls_shop_controller.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_shop_controller.viewvalues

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

- last_stand.gui.game_control.ls_shop_controller.Bundle — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.Bundle.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Bundle — INHERITS → last_stand.gui.game_control.ls_shop_controller.Bundle (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._request (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.getBundleByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.keyBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.ILSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__handleTokensUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__updateSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleDescrGroupKey (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleGroupID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleLimit (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleOrderInGroup (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleUrl (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._getPrice (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._initBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController._isWebShopBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.getBundleByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.keyBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.LSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController — INHERITS → last_stand.skeletons.ls_shop_controller.ILSShopController (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.Price — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.Price._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Price — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.Price._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Price — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.Price._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Price — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.Price.amount (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.Price — DECLARES_PROPERTY → last_stand.gui.game_control.ls_shop_controller.Price.currency (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.Price — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.ProgressPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.ShopSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.TokensBonus.formatValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.TokensBonus.getCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.TokensBonus.getTokens (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_shop_controller.TokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_shop_controller — IMPORTS → Event (Runtime module namespace reference)
- last_stand.gui.game_control.ls_shop_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.game_control.ls_shop_controller — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.game_control.ls_shop_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:02Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 136 relationships.
