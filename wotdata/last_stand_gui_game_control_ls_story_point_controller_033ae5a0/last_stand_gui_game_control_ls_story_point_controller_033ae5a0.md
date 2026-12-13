# last_stand.gui.game_control.ls_story_point_controller runtime API

- Module: last_stand.gui.game_control.ls_story_point_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:02Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_story_point_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Event", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "IGlobalListener", 
    "ILSController", 
    "ILSStoryPointController", 
    "LSStoryPointController", 
    "StoryPointsSettings", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "typing"
  ]
}

### last_stand.gui.game_control.ls_story_point_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache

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

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener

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

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController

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

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "isStoryPointReceived", 
    "onStoryPointStatusUpdated", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getIndex

- Kind: method
- Signature: (self, storyPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived

- Kind: method
- Signature: (self, storyPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.storyPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "_LSStoryPointController__handleTokensUpdate", 
    "_initStoryPoints", 
    "eventsCache", 
    "fini", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "init", 
    "isStoryPointReceived", 
    "lsCtrl", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._LSStoryPointController__handleTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._initStoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getIndex

- Kind: method
- Signature: (self, storyPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.isStoryPointReceived

- Kind: method
- Signature: (self, storyPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.selectedStoryPointID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.storyPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

### last_stand.gui.game_control.ls_story_point_controller.StoryPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "TOKEN_LIMIT", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_story_point_controller.g_clientUpdateManager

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.game_control.ls_story_point_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._LSStoryPointController__handleTokensUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._initStoryPoints (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.isStoryPointReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_METHOD → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController — INHERITS → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.StoryPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_story_point_controller — IMPORTS → Event (Runtime module namespace reference)
- last_stand.gui.game_control.ls_story_point_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_story_point_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:02Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 119 relationships.
