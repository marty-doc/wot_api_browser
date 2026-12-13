# gui.server_events.settings runtime API

- Module: gui.server_events.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:58Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### gui.server_events.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DOG_TAGS", 
    "IEventsCache", 
    "PERSONAL_RESERVES", 
    "TELECOM_RENTALS", 
    "WOT_PLUS", 
    "_CommendationsSettings", 
    "_DQSettings", 
    "_DogTagsRootSettings", 
    "_PMSettings", 
    "_PersonalReservesSettings", 
    "_QuestSettings", 
    "_TelecomRentalsSettings", 
    "_WotPlusSettings", 
    "_updatePMSettings", 
    "commendationsSettings", 
    "contextmanager", 
    "dailyQuestSettings", 
    "dependency", 
    "dogTagsSettings", 
    "expandGroup", 
    "get", 
    "getCommendationsSettings", 
    "getDQSettings", 
    "getDogTagsSettings", 
    "getNewCommonEvents", 
    "getPersonalReservesSettings", 
    "getTelecomRentalsSettings", 
    "getWotPlusSettings", 
    "isGroupMinimized", 
    "isNeedToShowHeaderAlert", 
    "isNewCommonEvent", 
    "isPMOperationNew", 
    "markHeaderAlertAsVisited", 
    "personalReservesSettings", 
    "telecomRentalsSettings", 
    "time", 
    "updateCommonEventsSettings", 
    "utils", 
    "visitEventGUI", 
    "visitEventsGUI", 
    "wotPlusSettings"
  ]
}

### gui.server_events.settings.COMMENDATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.settings.DOG_TAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.settings.IEventsCache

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

### gui.server_events.settings.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.settings.IEventsCache"
}

### gui.server_events.settings.PERSONAL_RESERVES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.settings.TELECOM_RENTALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.settings.WOT_PLUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.settings._CommendationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getSettingName", 
    "setLiveTagsEnable", 
    "setMessageEnable"
  ], 
  "bases": [
    "gui.shared.utils.SettingRootRecord"
  ]
}

### gui.server_events.settings._CommendationsSettings._getSettingName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._CommendationsSettings"
}

### gui.server_events.settings._CommendationsSettings.setLiveTagsEnable

- Kind: method
- Signature: (self, isEnable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._CommendationsSettings"
}

### gui.server_events.settings._CommendationsSettings.setMessageEnable

- Kind: method
- Signature: (self, isEnable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._CommendationsSettings"
}

### gui.server_events.settings._DQSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onPremMissionsTabDiscovered", 
    "setLastVisitedDQTab"
  ], 
  "bases": [
    "gui.shared.utils.SettingRecord"
  ]
}

### gui.server_events.settings._DQSettings.onPremMissionsTabDiscovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DQSettings"
}

### gui.server_events.settings._DQSettings.setLastVisitedDQTab

- Kind: method
- Signature: (self, lastVisitedDQTabIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DQSettings"
}

### gui.server_events.settings._DogTagsRootSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getSettingName", 
    "markComponentAsSeen", 
    "setAnimatedDogTagsVisited", 
    "setCustomizableDogTagsVisited", 
    "setLastVisitedDogTagsTab", 
    "setOnboardingEnabled", 
    "setSelectedAnimated", 
    "setSelectedCustomizable"
  ], 
  "bases": [
    "gui.shared.utils.SettingRootRecord"
  ]
}

### gui.server_events.settings._DogTagsRootSettings._getSettingName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.markComponentAsSeen

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.setAnimatedDogTagsVisited

- Kind: method
- Signature: (self, animatedDogTagsVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.setCustomizableDogTagsVisited

- Kind: method
- Signature: (self, customizableDogTagsVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.setLastVisitedDogTagsTab

- Kind: method
- Signature: (self, lastVisitedDogTagsTabIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.setOnboardingEnabled

- Kind: method
- Signature: (self, onboardingEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.setSelectedAnimated

- Kind: method
- Signature: (self, selectedAnimated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._DogTagsRootSettings.setSelectedCustomizable

- Kind: method
- Signature: (self, selectedCustomizable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._DogTagsRootSettings"
}

### gui.server_events.settings._PMSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "markOperationAsVisited"
  ], 
  "bases": [
    "gui.shared.utils.SettingRecord"
  ]
}

### gui.server_events.settings._PMSettings.markOperationAsVisited

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._PMSettings"
}

### gui.server_events.settings._PersonalReservesSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSettingName", 
    "addBoosterToCardHintsSeen", 
    "clearCardHintsSeen", 
    "setIsFirstTimeNotificationShown", 
    "setIsIntroPageShown"
  ], 
  "bases": [
    "gui.shared.utils.SettingRootRecord"
  ]
}

### gui.server_events.settings._PersonalReservesSettings._getSettingName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._PersonalReservesSettings"
}

### gui.server_events.settings._PersonalReservesSettings.addBoosterToCardHintsSeen

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._PersonalReservesSettings"
}

### gui.server_events.settings._PersonalReservesSettings.clearCardHintsSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._PersonalReservesSettings"
}

### gui.server_events.settings._PersonalReservesSettings.setIsFirstTimeNotificationShown

- Kind: method
- Signature: (self, isFirstTimeNotificationShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._PersonalReservesSettings"
}

### gui.server_events.settings._PersonalReservesSettings.setIsIntroPageShown

- Kind: method
- Signature: (self, isIntroPageShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._PersonalReservesSettings"
}

### gui.server_events.settings._QuestSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_getSettingName", 
    "removeCompleted", 
    "save", 
    "updateExpanded", 
    "updateVisited"
  ], 
  "bases": [
    "gui.shared.utils.SettingRootRecord"
  ]
}

### gui.server_events.settings._QuestSettings._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._QuestSettings"
}

### gui.server_events.settings._QuestSettings._getSettingName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._QuestSettings"
}

### gui.server_events.settings._QuestSettings.removeCompleted

- Kind: method
- Signature: (self, completedIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._QuestSettings"
}

### gui.server_events.settings._QuestSettings.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._QuestSettings"
}

### gui.server_events.settings._QuestSettings.updateExpanded

- Kind: method
- Signature: (self, eventID, isExpanded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._QuestSettings"
}

### gui.server_events.settings._QuestSettings.updateVisited

- Kind: method
- Signature: (self, visitSettingName, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._QuestSettings"
}

### gui.server_events.settings._TelecomRentalsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSettingName", 
    "resetRentPending", 
    "setRentPending", 
    "setTelecomRentalsBlockedState", 
    "setTelecomRentalsEnabledState"
  ], 
  "bases": [
    "gui.shared.utils.SettingRootRecord"
  ]
}

### gui.server_events.settings._TelecomRentalsSettings._getSettingName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._TelecomRentalsSettings"
}

### gui.server_events.settings._TelecomRentalsSettings.resetRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._TelecomRentalsSettings"
}

### gui.server_events.settings._TelecomRentalsSettings.setRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._TelecomRentalsSettings"
}

### gui.server_events.settings._TelecomRentalsSettings.setTelecomRentalsBlockedState

- Kind: method
- Signature: (self, isBlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._TelecomRentalsSettings"
}

### gui.server_events.settings._TelecomRentalsSettings.setTelecomRentalsEnabledState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._TelecomRentalsSettings"
}

### gui.server_events.settings._WotPlusSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_getSettingName", 
    "increaseDailyAttendance", 
    "setAdditionalXPEnabled", 
    "setAmountOfDailyAttendance", 
    "setBadgesEnabled", 
    "setBattleBonusesState", 
    "setBattlePassEnabled", 
    "setCrewAssistantEnabled", 
    "setDailyAttendancesState", 
    "setExcludedMapState", 
    "setFreeDemountingState", 
    "setGoldReserveEnabledState", 
    "setIsFirstTime", 
    "setOptionalDevicesAssistantEnabled", 
    "setPassiveXpState", 
    "setProBoostEnabled", 
    "setServiceRecordCustomizationEnabled", 
    "setWotPlusEnabledState"
  ], 
  "bases": [
    "gui.shared.utils.SettingRootRecord"
  ]
}

### gui.server_events.settings._WotPlusSettings._getSettingName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.increaseDailyAttendance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setAdditionalXPEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setAmountOfDailyAttendance

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setBadgesEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setBattleBonusesState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setBattlePassEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setCrewAssistantEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setDailyAttendancesState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setExcludedMapState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setFreeDemountingState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setGoldReserveEnabledState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setIsFirstTime

- Kind: method
- Signature: (self, isFirstTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setOptionalDevicesAssistantEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setPassiveXpState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setProBoostEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setServiceRecordCustomizationEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._WotPlusSettings.setWotPlusEnabledState

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.settings._WotPlusSettings"
}

### gui.server_events.settings._updatePMSettings

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.commendationsSettings

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.dailyQuestSettings

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.dogTagsSettings

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.expandGroup

- Kind: function
- Signature: (groupID, isExpanded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.get

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getCommendationsSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getDQSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getDogTagsSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getNewCommonEvents

- Kind: function
- Signature: (events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getPersonalReservesSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getTelecomRentalsSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.getWotPlusSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.isGroupMinimized

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.isNeedToShowHeaderAlert

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.isNewCommonEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.isPMOperationNew

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.markHeaderAlertAsVisited

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.personalReservesSettings

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.telecomRentalsSettings

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.updateCommonEventsSettings

- Kind: function
- Signature: (svrEvents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.visitEventGUI

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.visitEventsGUI

- Kind: function
- Signature: (events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.settings.wotPlusSettings

- Kind: function
- Signature: (*args, **kwds)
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

- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.init (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.start (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_METHOD → gui.server_events.settings.IEventsCache.update (Runtime class dictionary)
- gui.server_events.settings.IEventsCache — DECLARES_PROPERTY → gui.server_events.settings.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.settings.IEventsCache — DECLARES_PROPERTY → gui.server_events.settings.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.settings.IEventsCache — DECLARES_PROPERTY → gui.server_events.settings.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.settings.IEventsCache — DECLARES_PROPERTY → gui.server_events.settings.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.settings.IEventsCache — DECLARES_PROPERTY → gui.server_events.settings.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.settings.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.settings._CommendationsSettings — DECLARES_METHOD → gui.server_events.settings._CommendationsSettings._getSettingName (Runtime class dictionary)
- gui.server_events.settings._CommendationsSettings — DECLARES_METHOD → gui.server_events.settings._CommendationsSettings.setLiveTagsEnable (Runtime class dictionary)
- gui.server_events.settings._CommendationsSettings — DECLARES_METHOD → gui.server_events.settings._CommendationsSettings.setMessageEnable (Runtime class dictionary)
- gui.server_events.settings._CommendationsSettings — INHERITS → gui.shared.utils.SettingRootRecord (Runtime class __bases__)
- gui.server_events.settings._DQSettings — DECLARES_METHOD → gui.server_events.settings._DQSettings.onPremMissionsTabDiscovered (Runtime class dictionary)
- gui.server_events.settings._DQSettings — DECLARES_METHOD → gui.server_events.settings._DQSettings.setLastVisitedDQTab (Runtime class dictionary)
- gui.server_events.settings._DQSettings — INHERITS → gui.shared.utils.SettingRecord (Runtime class __bases__)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings._getSettingName (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.markComponentAsSeen (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.setAnimatedDogTagsVisited (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.setCustomizableDogTagsVisited (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.setLastVisitedDogTagsTab (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.setOnboardingEnabled (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.setSelectedAnimated (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — DECLARES_METHOD → gui.server_events.settings._DogTagsRootSettings.setSelectedCustomizable (Runtime class dictionary)
- gui.server_events.settings._DogTagsRootSettings — INHERITS → gui.shared.utils.SettingRootRecord (Runtime class __bases__)
- gui.server_events.settings._PMSettings — DECLARES_METHOD → gui.server_events.settings._PMSettings.markOperationAsVisited (Runtime class dictionary)
- gui.server_events.settings._PMSettings — INHERITS → gui.shared.utils.SettingRecord (Runtime class __bases__)
- gui.server_events.settings._PersonalReservesSettings — DECLARES_METHOD → gui.server_events.settings._PersonalReservesSettings._getSettingName (Runtime class dictionary)
- gui.server_events.settings._PersonalReservesSettings — DECLARES_METHOD → gui.server_events.settings._PersonalReservesSettings.addBoosterToCardHintsSeen (Runtime class dictionary)
- gui.server_events.settings._PersonalReservesSettings — DECLARES_METHOD → gui.server_events.settings._PersonalReservesSettings.clearCardHintsSeen (Runtime class dictionary)
- gui.server_events.settings._PersonalReservesSettings — DECLARES_METHOD → gui.server_events.settings._PersonalReservesSettings.setIsFirstTimeNotificationShown (Runtime class dictionary)
- gui.server_events.settings._PersonalReservesSettings — DECLARES_METHOD → gui.server_events.settings._PersonalReservesSettings.setIsIntroPageShown (Runtime class dictionary)
- gui.server_events.settings._PersonalReservesSettings — INHERITS → gui.shared.utils.SettingRootRecord (Runtime class __bases__)
- gui.server_events.settings._QuestSettings — DECLARES_METHOD → gui.server_events.settings._QuestSettings._asdict (Runtime class dictionary)
- gui.server_events.settings._QuestSettings — DECLARES_METHOD → gui.server_events.settings._QuestSettings._getSettingName (Runtime class dictionary)
- gui.server_events.settings._QuestSettings — DECLARES_METHOD → gui.server_events.settings._QuestSettings.removeCompleted (Runtime class dictionary)
- gui.server_events.settings._QuestSettings — DECLARES_METHOD → gui.server_events.settings._QuestSettings.save (Runtime class dictionary)
- gui.server_events.settings._QuestSettings — DECLARES_METHOD → gui.server_events.settings._QuestSettings.updateExpanded (Runtime class dictionary)
- gui.server_events.settings._QuestSettings — DECLARES_METHOD → gui.server_events.settings._QuestSettings.updateVisited (Runtime class dictionary)
- gui.server_events.settings._QuestSettings — INHERITS → gui.shared.utils.SettingRootRecord (Runtime class __bases__)
- gui.server_events.settings._TelecomRentalsSettings — DECLARES_METHOD → gui.server_events.settings._TelecomRentalsSettings._getSettingName (Runtime class dictionary)
- gui.server_events.settings._TelecomRentalsSettings — DECLARES_METHOD → gui.server_events.settings._TelecomRentalsSettings.resetRentPending (Runtime class dictionary)
- gui.server_events.settings._TelecomRentalsSettings — DECLARES_METHOD → gui.server_events.settings._TelecomRentalsSettings.setRentPending (Runtime class dictionary)
- gui.server_events.settings._TelecomRentalsSettings — DECLARES_METHOD → gui.server_events.settings._TelecomRentalsSettings.setTelecomRentalsBlockedState (Runtime class dictionary)
- gui.server_events.settings._TelecomRentalsSettings — DECLARES_METHOD → gui.server_events.settings._TelecomRentalsSettings.setTelecomRentalsEnabledState (Runtime class dictionary)
- gui.server_events.settings._TelecomRentalsSettings — INHERITS → gui.shared.utils.SettingRootRecord (Runtime class __bases__)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings._getSettingName (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.increaseDailyAttendance (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setAdditionalXPEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setAmountOfDailyAttendance (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setBadgesEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setBattleBonusesState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setBattlePassEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setCrewAssistantEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setDailyAttendancesState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setExcludedMapState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setFreeDemountingState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setGoldReserveEnabledState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setIsFirstTime (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setPassiveXpState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setProBoostEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — DECLARES_METHOD → gui.server_events.settings._WotPlusSettings.setWotPlusEnabledState (Runtime class dictionary)
- gui.server_events.settings._WotPlusSettings — INHERITS → gui.shared.utils.SettingRootRecord (Runtime class __bases__)
- gui.server_events.settings — IMPORTS → gui.shared.utils (Runtime module namespace reference)
- gui.server_events.settings — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.settings — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:58Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 116 relationships.
