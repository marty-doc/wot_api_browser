# messenger.formatters.personal_missions_formatters runtime API

- Module: messenger.formatters.personal_missions_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:05Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### messenger.formatters.personal_missions_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "DEFAULT_MESSAGE", 
    "EOL", 
    "IEventsCache", 
    "IItemsCache", 
    "MessageData", 
    "NO_AWARD_LIST_FINISHED_QUEST", 
    "NO_AWARD_LIST_HONOR_POSTFIX", 
    "PM3_ROLE_TO_ICON_NAME", 
    "PMAdvancedCompletionFormatter", 
    "PMAdvancedQuestFormatter", 
    "PMBasicTokenQuestsFormatter", 
    "PMCardConditionsFormatter", 
    "PMCompletionFormatter", 
    "PMMedalsFormatter", 
    "PM_BRANCH", 
    "PersonalMissionsBasicFormatter", 
    "PersonalMissionsPointsTokensBonus", 
    "PersonalMissionsQuestAchievesFormatter", 
    "R", 
    "TokenQuestsSubFormatter", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "chain", 
    "constants", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_settings", 
    "getDefaultMessage", 
    "getPMAdvancedOperationAndQuest", 
    "getPotapovQuestPopUps", 
    "getRewardsForQuests", 
    "i18n", 
    "int2roman", 
    "pm", 
    "re"
  ]
}

### messenger.formatters.personal_missions_formatters.AsyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.DEFAULT_MESSAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.personal_missions_formatters.EOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.personal_missions_formatters.IEventsCache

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

### messenger.formatters.personal_missions_formatters.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

### messenger.formatters.personal_missions_formatters.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

### messenger.formatters.personal_missions_formatters.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

### messenger.formatters.personal_missions_formatters.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

### messenger.formatters.personal_missions_formatters.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache", 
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

### messenger.formatters.personal_missions_formatters.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

### messenger.formatters.personal_missions_formatters.IItemsCache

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

### messenger.formatters.personal_missions_formatters.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

### messenger.formatters.personal_missions_formatters.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache", 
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

### messenger.formatters.personal_missions_formatters.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache", 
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

### messenger.formatters.personal_missions_formatters.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

### messenger.formatters.personal_missions_formatters.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache", 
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

### messenger.formatters.personal_missions_formatters.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache", 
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

### messenger.formatters.personal_missions_formatters.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

### messenger.formatters.personal_missions_formatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.personal_missions_formatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.personal_missions_formatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

### messenger.formatters.personal_missions_formatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

### messenger.formatters.personal_missions_formatters.NO_AWARD_LIST_FINISHED_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.personal_missions_formatters.NO_AWARD_LIST_HONOR_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OPERATION_COMPLETE_PATTERN", 
    "_PERSONAL_MISSIONS_HONOR_TEMPLATE", 
    "_PERSONAL_MISSIONS_OPERATION_TEMPLATE", 
    "_PMAdvancedCompletionFormatter__eventsCache", 
    "_PMAdvancedCompletionFormatter__getCampaignName", 
    "_PMAdvancedCompletionFormatter__getOperationName", 
    "_PM_COMPAING_PATTERN", 
    "_PM_OPERATIONS_PATTERN", 
    "_PM_TOKEN_QUEST_PATTERNS", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getCampaignName

- Kind: method
- Signature: (self, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getOperationName

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter", 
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

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PMAdvancedQuestFormatter__MAX_AWARDS", 
    "_PMAdvancedQuestFormatter__PERSONAL_MISSIONS_ACHIEVES_CUSTOM_TEMPLATE", 
    "_PMAdvancedQuestFormatter__PM_PREFIX_PATTERN", 
    "_PMAdvancedQuestFormatter__QUEST_GROUP", 
    "_PMAdvancedQuestFormatter__TEMPLATE", 
    "_PMAdvancedQuestFormatter__TEMPLATE_AFFIRMATIVE", 
    "_PMAdvancedQuestFormatter__eventsCache", 
    "_PMAdvancedQuestFormatter__getButtonState", 
    "_PMAdvancedQuestFormatter__getMedalNotification", 
    "_PMAdvancedQuestFormatter__itemsCache", 
    "_PMAdvancedQuestFormatter__makeMessageData", 
    "_PMAdvancedQuestFormatter__packBonuses", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getButtonState

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getMedalNotification

- Kind: method
- Signature: (self, message, chainName, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "chainName", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__makeMessageData

- Kind: method
- Signature: (self, message, vehCDs, allVehs, operation, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "message", 
      "vehCDs", 
      "allVehs", 
      "operation", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__packBonuses

- Kind: method
- Signature: (self, bonuses, isOperationCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "isOperationCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter", 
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

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DEFAULT_TEMPLATE", 
    "_PMBasicTokenQuestsFormatter__PERSONAL_MISSIONS_CUSTOM_TEMPLATE", 
    "_PMBasicTokenQuestsFormatter__PM12_OPERATIONS_PATTERN", 
    "_PMBasicTokenQuestsFormatter__PM_TOKEN_QUEST_PATTERNS", 
    "_PMBasicTokenQuestsFormatter__REGEX_PATTERN_BADGE", 
    "_PMBasicTokenQuestsFormatter__TOKENS_NAME", 
    "_PMBasicTokenQuestsFormatter__eventsCache", 
    "_PMBasicTokenQuestsFormatter__formatSpecialMissions", 
    "_PMBasicTokenQuestsFormatter__getCamouflageGivenFor", 
    "_PMBasicTokenQuestsFormatter__getCamouflageUnlockedFor", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__formatSpecialMissions

- Kind: method
- Signature: (self, questIDs, pmQuestsIDs, message, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "questIDs", 
      "pmQuestsIDs", 
      "message", 
      "rewards"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageGivenFor

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageUnlockedFor

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter", 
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

### messenger.formatters.personal_missions_formatters.PMCardConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.personal_progress.formatters.DetailedProgressFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PMCompletionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BULLET", 
    "_PMCompletionFormatter__TANKMAN_BONUS_NAME", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PMCompletionFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMCompletionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 8638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMCompletionFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMCompletionFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 8626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMMedalsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractAchievements", 
    "formatPopUpRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.personal_missions_formatters.PMMedalsFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMMedalsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PMMedalsFormatter.formatPopUpRecords

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMMedalsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PM_BRANCH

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

### messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT_TEMPLATE", 
    "_PersonalMissionsBasicFormatter__PM_PREFIX_PATTERN", 
    "_isQuestOfThisGroup", 
    "getPopUps"
  ], 
  "bases": [
    "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_missions_formatters.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getTooltip", 
    "getUserName", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleSubset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PersonalMissionsQuestAchievesFormatter__eventsCache", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDossierPopUps", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter._getDossierPopUps

- Kind: method
- Signature: (self, dossierData, popUpRecords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierData", 
      "popUpRecords"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._waitForSyncItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter", 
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

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.personal_missions_formatters.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.first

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

### messenger.formatters.personal_missions_formatters.getDefaultMessage

- Kind: function
- Signature: (normal=, bold=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "normal", 
      "bold"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.getPMAdvancedOperationAndQuest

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

### messenger.formatters.personal_missions_formatters.getPotapovQuestPopUps

- Kind: function
- Signature: (message, isQuestOfThisGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "isQuestOfThisGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "questIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.personal_missions_formatters.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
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

- messenger.formatters.personal_missions_formatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.clear (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.fini (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getActionEntities (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getActions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getAllEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getAllQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getCompensation (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getGroups (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getItemAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getQuestByID (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getRentAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.init (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.start (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.stop (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IEventsCache.update (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IEventsCache.dailyQuests (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IEventsCache.isStarted (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IEventsCache.prefetcher (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IEventsCache.questsProgress (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IEventsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IItemsCache.fini (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IItemsCache.init (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.IItemsCache.update (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IItemsCache.items (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IItemsCache — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.MessageData — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.MessageData — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.MessageData._make (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.MessageData — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.MessageData._replace (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.MessageData — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.MessageData.data (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.MessageData — DECLARES_PROPERTY → messenger.formatters.personal_missions_formatters.MessageData.settings (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getCampaignName (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getOperationName (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter.format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getButtonState (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getMedalNotification (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__makeMessageData (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__packBonuses (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__formatSpecialMissions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageGivenFor (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageUnlockedFor (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter.format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMCardConditionsFormatter — INHERITS → gui.server_events.personal_progress.formatters.DetailedProgressFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMCompletionFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMCompletionFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMCompletionFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMCompletionFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMCompletionFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMMedalsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMMedalsFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMMedalsFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PMMedalsFormatter.formatPopUpRecords (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMMedalsFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter — INHERITS → messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus._format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.formatValue (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getTooltip (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getUserName (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.isShowInGUI (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters — IMPORTS → constants (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters — IMPORTS → personal_missions (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:05Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 128 relationships.
