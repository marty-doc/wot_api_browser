# grinch_progression.gui.impl.lobby.views.quests_helper runtime API

- Module: grinch_progression.gui.impl.lobby.views.quests_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:16Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.views.quests_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "CHAPTER", 
    "Complexity", 
    "IEventsCache", 
    "PREFIX", 
    "RANDOM", 
    "SEPARATOR", 
    "SPECIAL_ADD_PREFIX", 
    "VehicleRole", 
    "VehicleRoleStr", 
    "_STRING_TYPES", 
    "_splitQuestID", 
    "absolute_import", 
    "areAllQuestsCompleted", 
    "dependency", 
    "getChupterNum", 
    "getDailyModifiersQuest", 
    "getRoleStr", 
    "getSpecialQuestQuestByToken", 
    "getSpecialQuestQuests", 
    "getWeekendQuests", 
    "isDailyModifiersQuest", 
    "isGrinchQuest", 
    "isGrinchRandom", 
    "isGrinchWeekendQuestID", 
    "isSpecialQuest", 
    "isSpecialQuestQuest", 
    "makeSpecialQuestIDFromToken", 
    "sortRandomDailyQuestKey", 
    "sortWeekendQuestKey", 
    "typing", 
    "vehicleRoleStrToModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_helper.CHAPTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.Complexity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "EASY", 
    "HARD", 
    "MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache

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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache", 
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

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.RANDOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.SEPARATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.SPECIAL_ADD_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRoleStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.quests_helper._splitQuestID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "questID", 
      "partsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.areAllQuestsCompleted

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.getChupterNum

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.getDailyModifiersQuest

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.getRoleStr

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.getSpecialQuestQuestByToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.getSpecialQuestQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.getWeekendQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.isDailyModifiersQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.isGrinchQuest

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.isGrinchRandom

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.isGrinchWeekendQuestID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "questID", 
      "neededRole"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.isSpecialQuest

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.isSpecialQuestQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.makeSpecialQuestIDFromToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.sortRandomDailyQuestKey

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.sortWeekendQuestKey

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.quests_helper.vehicleRoleStrToModel

- Kind: function
- Signature: (roleStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roleStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 24, 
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

- grinch_progression.gui.impl.lobby.views.quests_helper.Complexity — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCompensation (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getGroups (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getItemAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRentAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.start (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.stop (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isStarted (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.prefetcher (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.questsProgress (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRoleStr — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:16Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 62 relationships.
