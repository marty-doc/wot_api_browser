# gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip runtime API

- Module: gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:43Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IEventsCache", 
    "MissionsCategoryTooltip", 
    "MissionsCategoryTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache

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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MissionsCategoryTooltip__eventsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_missions_30/tooltips/missions_category_tooltip.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getMaxLevel", 
    "getMinLevel", 
    "getOperationName", 
    "setCategory", 
    "setMaxLevel", 
    "setMinLevel", 
    "setOperationName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getMinLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getOperationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setMaxLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setMinLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setOperationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/missions_category_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getMaxLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getMinLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.getOperationName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setMaxLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setMinLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel.setOperationName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.MissionsCategoryTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.tooltips.missions_category_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:43Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 96 relationships.
