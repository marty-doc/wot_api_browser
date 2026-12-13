# last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter runtime API

- Module: last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:12Z
- Symbols: 225
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "DailyMissionsSettings", 
    "DailyQuestsTooltip", 
    "IEventsCache", 
    "ILSController", 
    "ILSQuestsUICache", 
    "MISSIONS_ALIASES", 
    "PointsTooltipView", 
    "QuestsCardPresenter", 
    "QuestsViewModel", 
    "R", 
    "SequenceIDGenerator", 
    "ServerEventAbstract", 
    "SimpleNotifier", 
    "UserMissionChildPresenter", 
    "ViewComponent", 
    "_R_BACKPORT_TOOLTIP", 
    "absolute_import", 
    "bonusFrmt", 
    "constants", 
    "createTooltipData", 
    "dependency", 
    "fillRewards", 
    "first", 
    "getQuestFinishTimeLeft", 
    "postbattleFrmt", 
    "replaceNoneKwargsModel", 
    "showRewardPathView", 
    "time_utils", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyMissionsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BADGE_MISSION_QUEST", 
    "DAILY_MISSION_QUEST_PREFIX", 
    "DAILY_MISSION_TOKEN_FORMAT", 
    "DAILY_MISSION_TOKEN_PREFIX", 
    "DAILY_MISSION_TOKEN_TTL", 
    "TOKEN_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache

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

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController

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

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.MISSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PointsTooltipView__ctx", 
    "_PointsTooltipView__isPostBattle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_QuestsCardPresenter__eventsCache", 
    "_QuestsCardPresenter__fillViewModel", 
    "_QuestsCardPresenter__getActiveQuest", 
    "_QuestsCardPresenter__getFirstBonusConditionCumulativeProgress", 
    "_QuestsCardPresenter__getFirstConditionIcon", 
    "_QuestsCardPresenter__getTimeToStatusChange", 
    "_QuestsCardPresenter__initQuest", 
    "_QuestsCardPresenter__isDailyQuest", 
    "_QuestsCardPresenter__lsCtrl", 
    "_QuestsCardPresenter__onClick", 
    "_QuestsCardPresenter__onMarkAsViewed", 
    "_QuestsCardPresenter__onNotifyStatusChange", 
    "_QuestsCardPresenter__onSyncQuestCompleted", 
    "_QuestsCardPresenter__onTokensUpdated", 
    "_QuestsCardPresenter__questsCache", 
    "_QuestsCardPresenter__setWidgetState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getFirstConditionKeyName", 
    "_init", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__fillViewModel

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest

- Kind: method
- Signature: (self, checker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon

- Kind: method
- Signature: (self, quest, questConditions, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__initQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__setWidgetState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getFirstConditionKeyName

- Kind: method
- Signature: (self, questConditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_initialize", 
    "getAllDailyCompleted", 
    "getAnimateCompletion", 
    "getBonuses", 
    "getBonusesType", 
    "getConditionName", 
    "getCurrentProgress", 
    "getDescription", 
    "getEarned", 
    "getId", 
    "getIsCompleted", 
    "getIsHidden", 
    "getMaximumProgress", 
    "getName", 
    "getResetTime", 
    "onClick", 
    "onMarkAsViewed", 
    "setAllDailyCompleted", 
    "setAnimateCompletion", 
    "setBonuses", 
    "setConditionName", 
    "setCurrentProgress", 
    "setDescription", 
    "setEarned", 
    "setId", 
    "setIsCompleted", 
    "setIsHidden", 
    "setMaximumProgress", 
    "setName", 
    "setResetTime"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAllDailyCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAnimateCompletion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getConditionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getMaximumProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAllDailyCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAnimateCompletion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setConditionName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsHidden

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setMaximumProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setResetTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_ServerEventAbstract__isForCurrentPeriphery", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_connectionMgr", 
    "_data", 
    "_getTokenSaleState", 
    "_groupID", 
    "_id", 
    "getActiveTimeIntervals", 
    "getBonuses", 
    "getData", 
    "getDescription", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFinishTimeRaw", 
    "getFinishTimeRawInUTC", 
    "getGroupID", 
    "getID", 
    "getIconID", 
    "getNearestActivityTimeLeft", 
    "getNotificationText", 
    "getParents", 
    "getParentsName", 
    "getPriority", 
    "getStartTime", 
    "getStartTimeLeft", 
    "getStartTimeRaw", 
    "getTimeFromStartTillNow", 
    "getType", 
    "getUserName", 
    "getUserType", 
    "getWeekDays", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompleted", 
    "isGuiDisabled", 
    "isHidden", 
    "isIGR", 
    "isOutOfDate", 
    "isRawAvailable", 
    "isShowedPostBattle", 
    "isStarted", 
    "isTokensOnSale", 
    "isTokensOnSaleDynamic", 
    "isValidVehicleCondition", 
    "setGroupID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._getTokenSaleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getActiveTimeIntervals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRawInUTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNearestActivityTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNotificationText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getTimeFromStartTillNow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getWeekDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isOutOfDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isRawAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isShowedPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSaleDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isValidVehicleCondition

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.setGroupID

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier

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

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter._R_BACKPORT_TOOLTIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.fillRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.getQuestFinishTimeLeft

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.showRewardPathView

- Kind: function
- Signature: (openFromQuestCard=False)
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

- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyMissionsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__initQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__setWidgetState (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getFirstConditionKeyName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._init (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAllDailyCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAnimateCompletion (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonusesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getConditionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getEarned (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getMaximumProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getResetTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAllDailyCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAnimateCompletion (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setConditionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setEarned (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setMaximumProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setResetTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkConditions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getData (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getGroupID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getIconID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParentsName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getPriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getType (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserType (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isIGR (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.setGroupID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter — IMPORTS → constants (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter — IMPORTS → gui.server_events.cond_formatters.bonus (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter — IMPORTS → gui.server_events.cond_formatters.postbattle (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:12Z | runtime_introspection | Read-only REPL inventory: 225 symbols and 224 relationships.
