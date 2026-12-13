# gui.server_events.finders runtime API

- Module: gui.server_events.finders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:54Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### gui.server_events.finders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "ADD_PERSONAL_MISSION_TOKEN", 
    "CHAMPION_BADGES_BY_BRANCH", 
    "CHAMPION_BADGE_AT_OPERATION_ID", 
    "FINAL_PERSONAL_MISSION_TOKEN", 
    "FINAL_PT_TOKEN_PREFIX", 
    "IEventsCache", 
    "MAIN_PERSONAL_MISSION_TOKEN", 
    "NO_AWARD_LIST_FINISHED_CAMPAIGN_TOKEN", 
    "NO_AWARD_LIST_FINISHED_QUEST", 
    "NO_AWARD_LIST_HONOR_POSTFIX", 
    "NO_AWARD_LIST_MILESTONE_QUEST_POSTFIX", 
    "NO_AWARD_LIST_MILESTONE_QUEST_PREFIX", 
    "NO_AWARD_LIST_OPERATION_FINISHED_HONOR_QUEST", 
    "NO_AWARD_LIST_OPERATION_REWARD_QUEST", 
    "NO_AWARD_LIST_PM_BASE_TOKEN", 
    "NO_AWARD_LIST_PM_REWARD_CLAIMED", 
    "NO_AWARD_LIST_QUEST_PREFIXES", 
    "NO_AWARD_LIST_QUEST_PREFIX_TEMPLATE", 
    "NO_AWARD_LIST_VEHICLE_DETAIL_TOKEN", 
    "OPERATIONS_TOKENS_PATTERNS", 
    "PERSONAL_MISSION_BADGES_TOKEN", 
    "PERSONAL_MISSION_COMPLETE_TOKEN", 
    "PERSONAL_MISSION_TOKEN", 
    "PM_BRANCH", 
    "PM_FINAL_TOKEN_QUEST_IDS_BY_OPERATION_ID", 
    "PM_NO_AWARD_LIST_QUESTS_PREFIX", 
    "PM_OPERATION_POINTS_TOKEN", 
    "PM_POINTS_POSTFIX", 
    "PM_POINTS_PREFIX", 
    "PM_POINTS_TOKEN", 
    "PT_TOKEN_PREFIX", 
    "addQuestTokenFinder", 
    "badgeBonusFinder", 
    "branchName", 
    "dependency", 
    "findFirst", 
    "first", 
    "getAdditionalTokenQuestIdByOperationId", 
    "getBranchByOperationId", 
    "getFinalTokenQuestIdByOperationId", 
    "getOperationCompleteToken", 
    "getPMNoAwardListMilestones", 
    "getPersonalMissionDataFromToken", 
    "getQuestByTokenAndBonus", 
    "getQuestsByToken", 
    "getQuestsByTokenAndBonus", 
    "isPMNoAwardListMilestone", 
    "isPMPoints", 
    "isPMQuestRegExp", 
    "mainQuestTokenFinder", 
    "multipleTokenFinder", 
    "operationCompletionBonusFinder", 
    "pmPointsTokenFinder", 
    "pmTokenDetector", 
    "re", 
    "tokenBonusFinder", 
    "tokenFinder"
  ]
}

### gui.server_events.finders.ADD_PERSONAL_MISSION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.FINAL_PERSONAL_MISSION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.FINAL_PT_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.IEventsCache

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

### gui.server_events.finders.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

### gui.server_events.finders.MAIN_PERSONAL_MISSION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_FINISHED_CAMPAIGN_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_FINISHED_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_HONOR_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_MILESTONE_QUEST_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_MILESTONE_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_OPERATION_FINISHED_HONOR_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_OPERATION_REWARD_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_PM_BASE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_PM_REWARD_CLAIMED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_QUEST_PREFIX_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.NO_AWARD_LIST_VEHICLE_DETAIL_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.OPERATIONS_TOKENS_PATTERNS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### gui.server_events.finders.PERSONAL_MISSION_BADGES_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PERSONAL_MISSION_COMPLETE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PERSONAL_MISSION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PM_BRANCH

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

### gui.server_events.finders.PM_FINAL_TOKEN_QUEST_IDS_BY_OPERATION_ID

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.server_events.finders.PM_NO_AWARD_LIST_QUESTS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PM_OPERATION_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PM_POINTS_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PM_POINTS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PM_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.PT_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.addQuestTokenFinder

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.badgeBonusFinder

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.branchName

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.finders.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getAdditionalTokenQuestIdByOperationId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getBranchByOperationId

- Kind: function
- Signature: (operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getFinalTokenQuestIdByOperationId

- Kind: function
- Signature: (operationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getOperationCompleteToken

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getPMNoAwardListMilestones

- Kind: function
- Signature: (quests, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getPersonalMissionDataFromToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getQuestByTokenAndBonus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getQuestsByToken

- Kind: function
- Signature: (quests, tokenFinder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.getQuestsByTokenAndBonus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.isPMNoAwardListMilestone

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.isPMPoints

- Kind: function
- Signature: (tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.mainQuestTokenFinder

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.multipleTokenFinder

- Kind: function
- Signature: (tokenIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.operationCompletionBonusFinder

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.pmPointsTokenFinder

- Kind: function
- Signature: (operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.pmTokenDetector

- Kind: function
- Signature: (operations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.tokenBonusFinder

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.finders.tokenFinder

- Kind: function
- Signature: (tokenID)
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

- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.init (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.start (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_METHOD → gui.server_events.finders.IEventsCache.update (Runtime class dictionary)
- gui.server_events.finders.IEventsCache — DECLARES_PROPERTY → gui.server_events.finders.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.finders.IEventsCache — DECLARES_PROPERTY → gui.server_events.finders.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.finders.IEventsCache — DECLARES_PROPERTY → gui.server_events.finders.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.finders.IEventsCache — DECLARES_PROPERTY → gui.server_events.finders.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.finders.IEventsCache — DECLARES_PROPERTY → gui.server_events.finders.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.finders.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.finders.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.finders — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.finders — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:54Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 60 relationships.
