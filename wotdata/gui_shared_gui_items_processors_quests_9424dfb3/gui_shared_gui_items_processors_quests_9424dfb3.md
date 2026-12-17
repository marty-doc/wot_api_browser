# gui.shared.gui_items.processors.quests runtime API

- Module: gui.shared.gui_items.processors.quests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:46Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.quests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BigWorld", 
    "DISCARDABLE_OPERATIONS_IDS", 
    "EVENT_TYPE", 
    "IEventsCache", 
    "ITEM_TYPES", 
    "NotificationPriorityLevel", 
    "PMActivateSeason", 
    "PMDiscard", 
    "PMGetQuestRewards", 
    "PMGetReward", 
    "PMGetTankwomanReward", 
    "PMOperationSelect", 
    "PMPause", 
    "PMPawn", 
    "PMQuestSelect", 
    "PM_BRANCH", 
    "PM_SUIT_OP_PLUGIN_ERR_RESPONSE", 
    "Processor", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "_PMGetReward", 
    "_PMRequest", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "listvalues", 
    "logging", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "operator", 
    "plugins", 
    "tankmen", 
    "typing"
  ]
}

### gui.shared.gui_items.processors.quests.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.shared.gui_items.processors.quests.IEventsCache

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

### gui.shared.gui_items.processors.quests.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache"
}

### gui.shared.gui_items.processors.quests.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache"
}

### gui.shared.gui_items.processors.quests.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache"
}

### gui.shared.gui_items.processors.quests.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache"
}

### gui.shared.gui_items.processors.quests.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache", 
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

### gui.shared.gui_items.processors.quests.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.quests.IEventsCache"
}

### gui.shared.gui_items.processors.quests.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.shared.gui_items.processors.quests.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.quests.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMActivateSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PMActivateSeason__eventsCache", 
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMRequest"
  ]
}

### gui.shared.gui_items.processors.quests.PMActivateSeason._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMActivateSeason", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMActivateSeason._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMActivateSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMActivateSeason._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMActivateSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMActivateSeason._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMActivateSeason", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMDiscard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessagePrefix", 
    "_request", 
    "_successHandler", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMRequest"
  ]
}

### gui.shared.gui_items.processors.quests.PMDiscard._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMDiscard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMDiscard._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMDiscard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMDiscard._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMDiscard", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMGetQuestRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.quests.PMGetQuestRewards._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMGetQuestRewards", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMGetQuestRewards._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMGetQuestRewards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMGetQuestRewards._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMGetQuestRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMGetQuestRewards._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMGetQuestRewards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMGetReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMGetReward"
  ]
}

### gui.shared.gui_items.processors.quests.PMGetTankwomanReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMessagePrefix"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMGetReward"
  ]
}

### gui.shared.gui_items.processors.quests.PMGetTankwomanReward._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMGetTankwomanReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMOperationSelect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PMOperationSelect__eventsCache", 
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMRequest"
  ]
}

### gui.shared.gui_items.processors.quests.PMOperationSelect._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMOperationSelect", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMOperationSelect._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMOperationSelect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMOperationSelect._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMOperationSelect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMOperationSelect._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMOperationSelect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPause

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMessagePrefix", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMRequest"
  ]
}

### gui.shared.gui_items.processors.quests.PMPause._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPause", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPause._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPause", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPause._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPause", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPawn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request", 
    "_successHandler", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.quests.PMPawn._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPawn", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPawn._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPawn", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPawn._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPawn", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMPawn._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMPawn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMQuestSelect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_removeFromSameChain", 
    "_request", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMRequest"
  ]
}

### gui.shared.gui_items.processors.quests.PMQuestSelect._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMQuestSelect", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMQuestSelect._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMQuestSelect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMQuestSelect._removeFromSameChain

- Kind: method
- Signature: (self, quests, newQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMQuestSelect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quests", 
      "newQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PMQuestSelect._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.PMQuestSelect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.shared.gui_items.processors.quests.PM_SUIT_OP_PLUGIN_ERR_RESPONSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.processors.quests.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.quests.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.quests.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.quests.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.quests._PMGetReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.quests._PMGetReward._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMGetReward", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMGetReward._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMGetReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMGetReward._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMGetReward", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_getQuestsData", 
    "_getQuestsNames", 
    "_pushMessage", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.quests._PMRequest._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest._getQuestsData

- Kind: method
- Signature: (self, methodcaller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodcaller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest._getQuestsNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest._pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "text", 
      "title", 
      "priority", 
      "messageType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:enumerations.EnumItem>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._PMRequest._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.quests._PMRequest", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/quests.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests._logger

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

### gui.shared.gui_items.processors.quests.first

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

### gui.shared.gui_items.processors.quests.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.quests.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "sysMsgKey", 
      "defaultSysMsgKey", 
      "auxData"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.quests.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sysMsgKey", 
      "auxData"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.quests.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 23, 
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

- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.start (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.stop (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.processors.quests.IEventsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.quests.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.quests.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.quests.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.quests.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.gui_items.processors.quests.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.quests.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.quests.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.NotificationPriorityLevel — DECLARES_METHOD → gui.shared.gui_items.processors.quests.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMActivateSeason — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMActivateSeason._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMActivateSeason — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMActivateSeason._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMActivateSeason — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMActivateSeason._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMActivateSeason — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMActivateSeason._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMActivateSeason — INHERITS → gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMDiscard — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMDiscard._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMDiscard — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMDiscard._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMDiscard — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMDiscard._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMDiscard — INHERITS → gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMGetQuestRewards — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMGetQuestRewards._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMGetQuestRewards — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMGetQuestRewards._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMGetQuestRewards — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMGetQuestRewards._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMGetQuestRewards — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMGetQuestRewards._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMGetQuestRewards — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMGetReward — INHERITS → gui.shared.gui_items.processors.quests._PMGetReward (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMGetTankwomanReward — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMGetTankwomanReward._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMGetTankwomanReward — INHERITS → gui.shared.gui_items.processors.quests._PMGetReward (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMOperationSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMOperationSelect._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMOperationSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMOperationSelect._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMOperationSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMOperationSelect._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMOperationSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMOperationSelect._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMOperationSelect — INHERITS → gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMPause — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPause._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPause — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPause._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPause — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPause._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPause — INHERITS → gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMPawn — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPawn._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPawn — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPawn._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPawn — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPawn._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPawn — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMPawn._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMPawn — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PMQuestSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMQuestSelect._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMQuestSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMQuestSelect._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMQuestSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMQuestSelect._removeFromSameChain (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMQuestSelect — DECLARES_METHOD → gui.shared.gui_items.processors.quests.PMQuestSelect._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.PMQuestSelect — INHERITS → gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.quests.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.quests._PMGetReward — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMGetReward._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMGetReward — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMGetReward._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMGetReward — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMGetReward._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMGetReward — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._getMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._getQuestsData (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._getQuestsNames (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._pushMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._request (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — DECLARES_METHOD → gui.shared.gui_items.processors.quests._PMRequest._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.quests._PMRequest — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.quests — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.quests — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.processors.quests — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → operator (Runtime module namespace reference)
- gui.shared.gui_items.processors.quests — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:46Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 132 relationships.
