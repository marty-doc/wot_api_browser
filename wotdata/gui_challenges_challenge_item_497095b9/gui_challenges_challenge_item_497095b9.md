# gui.challenges.challenge_item runtime API

- Module: gui.challenges.challenge_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:35Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.challenges.challenge_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ChallengeItem", 
    "ChallengesMissions", 
    "IEventsCache", 
    "IItemsCache", 
    "R", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getSettings", 
    "logging", 
    "time_utils", 
    "typing"
  ]
}

### gui.challenges.challenge_item.ChallengeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_ChallengeItem__eventsCache", 
    "_ChallengeItem__itemsCache", 
    "allowedCompletions", 
    "attempts", 
    "challengeID", 
    "challengeType", 
    "difficulty", 
    "expireTime", 
    "finishTime", 
    "freeRestartsPerCompletion", 
    "getTokenID", 
    "isAvailable", 
    "isExpiringSoon", 
    "isVisited", 
    "iterQuests", 
    "mainRewardType", 
    "name", 
    "priority", 
    "questsIDs", 
    "restartPrice", 
    "startTime", 
    "usedFreeRestarts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.challenges.challenge_item.ChallengeItem.allowedCompletions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.attempts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.challengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.challengeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.difficulty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.expireTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.freeRestartsPerCompletion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.getTokenID

- Kind: method
- Signature: (self, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.ChallengeItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenge_item.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.ChallengeItem.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.isExpiringSoon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.isVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.iterQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.ChallengeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16419, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenge_item.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.ChallengeItem.mainRewardType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.questsIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.restartPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengeItem.usedFreeRestarts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.ChallengeItem"
}

### gui.challenges.challenge_item.ChallengesMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.challenges.challenge_item.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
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

### gui.challenges.challenge_item.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IEventsCache"
}

### gui.challenges.challenge_item.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IEventsCache"
}

### gui.challenges.challenge_item.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IEventsCache"
}

### gui.challenges.challenge_item.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IEventsCache"
}

### gui.challenges.challenge_item.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IEventsCache"
}

### gui.challenges.challenge_item.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.challenges.challenge_item.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IItemsCache"
}

### gui.challenges.challenge_item.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IItemsCache"
}

### gui.challenges.challenge_item.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenge_item.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenge_item.IItemsCache"
}

### gui.challenges.challenge_item.TIME_BEFORE_END_OF_EXPIRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.challenges.challenge_item._logger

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

### gui.challenges.challenge_item.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenge_item.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_helpers.py", 
    "first_line": 11, 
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

- gui.challenges.challenge_item.ChallengeItem — DECLARES_METHOD → gui.challenges.challenge_item.ChallengeItem.getTokenID (Runtime class dictionary)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_METHOD → gui.challenges.challenge_item.ChallengeItem.iterQuests (Runtime class dictionary)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.allowedCompletions (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.attempts (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.challengeID (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.challengeType (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.difficulty (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.expireTime (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.finishTime (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.freeRestartsPerCompletion (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.isAvailable (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.isExpiringSoon (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.isVisited (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.mainRewardType (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.name (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.priority (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.questsIDs (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.restartPrice (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.startTime (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — DECLARES_PROPERTY → gui.challenges.challenge_item.ChallengeItem.usedFreeRestarts (Runtime property descriptor)
- gui.challenges.challenge_item.ChallengeItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenge_item.ChallengesMissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.clear (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.fini (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getActions (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getCompensation (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getEvents (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getGroups (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getItemAction (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getRentAction (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.init (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.start (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.stop (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_METHOD → gui.challenges.challenge_item.IEventsCache.update (Runtime class dictionary)
- gui.challenges.challenge_item.IEventsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.challenges.challenge_item.IEventsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IEventsCache.isStarted (Runtime property descriptor)
- gui.challenges.challenge_item.IEventsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IEventsCache.prefetcher (Runtime property descriptor)
- gui.challenges.challenge_item.IEventsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IEventsCache.questsProgress (Runtime property descriptor)
- gui.challenges.challenge_item.IEventsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IEventsCache.waitForSync (Runtime property descriptor)
- gui.challenges.challenge_item.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenge_item.IItemsCache — DECLARES_METHOD → gui.challenges.challenge_item.IItemsCache.fini (Runtime class dictionary)
- gui.challenges.challenge_item.IItemsCache — DECLARES_METHOD → gui.challenges.challenge_item.IItemsCache.init (Runtime class dictionary)
- gui.challenges.challenge_item.IItemsCache — DECLARES_METHOD → gui.challenges.challenge_item.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.challenges.challenge_item.IItemsCache — DECLARES_METHOD → gui.challenges.challenge_item.IItemsCache.update (Runtime class dictionary)
- gui.challenges.challenge_item.IItemsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.challenges.challenge_item.IItemsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IItemsCache.items (Runtime property descriptor)
- gui.challenges.challenge_item.IItemsCache — DECLARES_PROPERTY → gui.challenges.challenge_item.IItemsCache.waitForSync (Runtime property descriptor)
- gui.challenges.challenge_item.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.challenges.challenge_item — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.challenges.challenge_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.challenges.challenge_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.challenges.challenge_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.challenges.challenge_item — IMPORTS → logging (Runtime module namespace reference)
- gui.challenges.challenge_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:35Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 93 relationships.
