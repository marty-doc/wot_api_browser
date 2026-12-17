# gui.server_events.cond_formatters.tokens runtime API

- Module: gui.server_events.cond_formatters.tokens
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:05Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.tokens

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ConditionFormatter", 
    "ConditionsFormatter", 
    "IEventsCache", 
    "PreFormattedTokenCondition", 
    "SoftException", 
    "TOKEN_SIZES", 
    "TokenConditionFormatter", 
    "TokensConditionFormatter", 
    "TokensMarathonFormatter", 
    "_PreFormattedTokenCondition", 
    "dependency", 
    "namedtuple", 
    "text_styles"
  ]
}

### gui.server_events.cond_formatters.tokens.ConditionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format", 
    "_getSortKey", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.tokens.ConditionFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.ConditionFormatter._getSortKey

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.ConditionFormatter.format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "addFormatter", 
    "format", 
    "getConditionFormatter", 
    "hasFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.addFormatter

- Kind: method
- Signature: (self, formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.format

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.getConditionFormatter

- Kind: method
- Signature: (self, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.hasFormatter

- Kind: method
- Signature: (self, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.IEventsCache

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

### gui.server_events.cond_formatters.tokens.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

### gui.server_events.cond_formatters.tokens.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

### gui.server_events.cond_formatters.tokens.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

### gui.server_events.cond_formatters.tokens.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

### gui.server_events.cond_formatters.tokens.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache", 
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

### gui.server_events.cond_formatters.tokens.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "eventsCache", 
    "getCounterText", 
    "getImage", 
    "gotCount", 
    "title"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
  ]
}

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getCounterText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getImage

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.gotCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition"
}

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition"
}

### gui.server_events.cond_formatters.tokens.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.server_events.cond_formatters.tokens.TOKEN_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.cond_formatters.tokens.TokenConditionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.tokens.TokenConditionFormatter.format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokenConditionFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter.format

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditions", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens.TokensMarathonFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BIG_ICONS_COUNT", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.tokens.TokensMarathonFormatter.format

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensMarathonFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/tokens.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PreFormattedTokenCondition(tokenID, styleID, eventID, needCount)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "eventID", 
    "needCount", 
    "styleID", 
    "tokenID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition", 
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

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PreFormattedTokenCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition", 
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

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PreFormattedTokenCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition", 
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

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.eventID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.needCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

### gui.server_events.cond_formatters.tokens.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.cond_formatters.tokens.ConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionFormatter._getSortKey (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter.addFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.ConditionsFormatter.hasFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.start (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.IEventsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getCounterText (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getImage (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.gotCount (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.title (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition — INHERITS → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TOKEN_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TokenConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.TokenConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokenConditionFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.TokensConditionFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.TokensConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TokensMarathonFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.tokens.TokensMarathonFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensMarathonFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_METHOD → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._asdict (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_METHOD → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._make (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_METHOD → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.eventID (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.needCount (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.styleID (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — DECLARES_PROPERTY → gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.tokenID (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.cond_formatters.tokens — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:05Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 95 relationships.
