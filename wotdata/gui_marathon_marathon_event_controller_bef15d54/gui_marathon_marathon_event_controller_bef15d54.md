# gui.marathon.marathon_event_controller runtime API

- Module: gui.marathon.marathon_event_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:53Z
- Symbols: 200
- Resources: 0

## Runtime symbols

### gui.marathon.marathon_event_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "IEventsCache", 
    "IItemsCache", 
    "IMarathonEventsController", 
    "MarathonEvent", 
    "MarathonEventsController", 
    "MarathonResourceManager", 
    "Notifiable", 
    "PeriodicNotifier", 
    "_events", 
    "dependency", 
    "getMarathons", 
    "isPlayerAccount", 
    "marathonCreator", 
    "sf_lobby"
  ]
}

### gui.marathon.marathon_event_controller.IEventsCache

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

### gui.marathon.marathon_event_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

### gui.marathon.marathon_event_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

### gui.marathon.marathon_event_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

### gui.marathon.marathon_event_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

### gui.marathon.marathon_event_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache", 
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

### gui.marathon.marathon_event_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

### gui.marathon.marathon_event_controller.IItemsCache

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

### gui.marathon.marathon_event_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

### gui.marathon.marathon_event_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache", 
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

### gui.marathon.marathon_event_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache", 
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

### gui.marathon.marathon_event_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

### gui.marathon.marathon_event_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache", 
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

### gui.marathon.marathon_event_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache", 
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

### gui.marathon.marathon_event_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

### gui.marathon.marathon_event_controller.IMarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.addMarathon

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_MarathonEvent__getHangarFlagHeaderIcon", 
    "_MarathonEvent__getHangarFlagStateIcon", 
    "_MarathonEvent__getProgress", 
    "_MarathonEvent__getRewardShownMarkKey", 
    "_MarathonEvent__getTooltip", 
    "_MarathonEvent__marathonFilterFunc", 
    "_MarathonEvent__rewardQuestsFilterFunc", 
    "_MarathonEvent__setScreenWasShown", 
    "_MarathonEvent__styleQuestFilterFunc", 
    "_eventsCache", 
    "_getQuestsWithRewards", 
    "_getRemainingRewards", 
    "_getUrl", 
    "_itemsCache", 
    "_lobbyContext", 
    "_packRewards", 
    "backBtnLabel", 
    "checkForWarnings", 
    "getClosestStatusUpdateTime", 
    "getExtraTimeToBuy", 
    "getFinishSaleTime", 
    "getHangarFlag", 
    "getMarathonDiscount", 
    "getMarathonFlagState", 
    "getMarathonPostProgress", 
    "getMarathonPostProgressionDiscount", 
    "getMarathonProgress", 
    "getMarathonQuests", 
    "getMarathonStyleUrlIgb", 
    "getMarathonVehicleUrl", 
    "getMarathonVehicleUrlIgb", 
    "getPreviewBuyBtnData", 
    "getQuestsData", 
    "getRewardsForQuestNumber", 
    "getState", 
    "getStyleQuestReward", 
    "getTokensData", 
    "getTooltipHeader", 
    "getUrl", 
    "getVehicleCrewReward", 
    "getVehiclePreviewTitleTooltip", 
    "hasIgbLink", 
    "icons", 
    "isAvailable", 
    "isEnabled", 
    "isPostRewardObtained", 
    "isRewardObtained", 
    "label", 
    "prbEntity", 
    "prefix", 
    "remainingPackedRewards", 
    "remainingRewards", 
    "rewardPostfix", 
    "setState", 
    "showFlagTooltipBottom", 
    "showRewardScreen", 
    "showRewardVideo", 
    "styleID", 
    "tabTooltip", 
    "tooltips", 
    "updateQuestsData", 
    "vehicle", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagStateIcon

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progressType", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getRewardShownMarkKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__marathonFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "q"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__setScreenWasShown

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__styleQuestFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "q"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._getQuestsWithRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._getRemainingRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._getUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "urlType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "marathonUrl"
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent._packRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.backBtnLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.checkForWarnings

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getClosestStatusUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getExtraTimeToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getFinishSaleTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonFlagState

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgressionDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonStyleUrlIgb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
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

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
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

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrlIgb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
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

### gui.marathon.marathon_event_controller.MarathonEvent.getPreviewBuyBtnData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getRewardsForQuestNumber

- Kind: method
- Signature: (self, questNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getStyleQuestReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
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

### gui.marathon.marathon_event_controller.MarathonEvent.getVehicleCrewReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.getVehiclePreviewTitleTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.hasIgbLink

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.icons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.isPostRewardObtained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.isRewardObtained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.remainingPackedRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.remainingRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.rewardPostfix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.setState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.showFlagTooltipBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.showRewardScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.showRewardVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.tabTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.tooltips

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.updateQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEvent.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEvent.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

### gui.marathon.marathon_event_controller.MarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_MarathonEventsController__checkEvents", 
    "_MarathonEventsController__findByPrefix", 
    "_MarathonEventsController__getClosestStatusUpdateTime", 
    "_MarathonEventsController__onSyncCompleted", 
    "_MarathonEventsController__onViewLoaded", 
    "_MarathonEventsController__reloadNotification", 
    "_MarathonEventsController__stop", 
    "_MarathonEventsController__tryShowRewardScreen", 
    "_MarathonEventsController__updateFlagState", 
    "_eventsCache", 
    "_itemsCache", 
    "addMarathon", 
    "app", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "fini", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IMarathonEventsController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__checkEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__findByPrefix

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__getClosestStatusUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onSyncCompleted

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onViewLoaded

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__reloadNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__tryShowRewardScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__updateFlagState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.addMarathon

- Kind: method
- Signature: (self, marathonEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marathonEvent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

### gui.marathon.marathon_event_controller.MarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getDateTimeText", 
    "_getIcons", 
    "_getIconsResource", 
    "_getLabelObject", 
    "_getResouce", 
    "_getTitleMakeTooltip", 
    "_getTooltipString", 
    "_getTooltips", 
    "_getVehiclePreviewBodyString", 
    "_initialize", 
    "getBuyBtnDisabledData", 
    "getBuyBtnDiscountData", 
    "getBuyBtnEnabledData", 
    "getEmptyTooltip", 
    "getExtraTimeToBuy", 
    "getHangarFlag", 
    "getHangarFlagTooltip", 
    "getTitleNotStartedTooltip", 
    "getTitleTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getDateTimeText

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getIconsResource

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getLabelObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getResouce

- Kind: method
- Signature: (self, obj, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getTitleMakeTooltip

- Kind: method
- Signature: (self, tooltipBody, addInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tooltipBody", 
      "addInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltipString

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._getVehiclePreviewBodyString

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDisabledData

- Kind: method
- Signature: (self, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasIgbLink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDiscountData

- Kind: method
- Signature: (self, discount, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "discount", 
      "hasIgbLink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnEnabledData

- Kind: method
- Signature: (self, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasIgbLink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getEmptyTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getExtraTimeToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlagTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleNotStartedTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleTooltip

- Kind: method
- Signature: (self, finishSaleTime, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "finishSaleTime", 
      "discount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.marathon.marathon_event_controller.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event_controller.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.getMarathons

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.marathonCreator

- Kind: function
- Signature: (event=<class 'gui.marathon.marathon_event.MarathonEvent'>, resourceManager=<class 'gui.marathon.marathon_resource_manager.MarathonResourceManager'>)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "resourceManager"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_event_controller.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.clear (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.start (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.stop (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IEventsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IItemsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IItemsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event_controller.IItemsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IItemsCache.items (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IItemsCache — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__checkEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__findByPrefix (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onSyncCompleted (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onViewLoaded (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__reloadNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__stop (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__tryShowRewardScreen (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__updateFlagState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.addMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.delMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.fini (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getMarathons (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getPrefix (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.onDisconnected (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyInited (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyStarted (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEventsController.app (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEventsController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEventsController — INHERITS → skeletons.gui.game_control.IMarathonEventsController (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagStateIcon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getProgress (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getRewardShownMarkKey (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__marathonFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__setScreenWasShown (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__styleQuestFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._getQuestsWithRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._getRemainingRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._getUrl (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent._packRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.checkForWarnings (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getFinishSaleTime (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonDiscount (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonFlagState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgress (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgressionDiscount (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonProgress (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonStyleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrl (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getPreviewBuyBtnData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getRewardsForQuestNumber (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getStyleQuestReward (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getTooltipHeader (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getUrl (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getVehicleCrewReward (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.getVehiclePreviewTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.hasIgbLink (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.isAvailable (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.isEnabled (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.isPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.isRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.setState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.showRewardScreen (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.showRewardVideo (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonEvent.updateQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.backBtnLabel (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.icons (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.label (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.prbEntity (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.prefix (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.remainingPackedRewards (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.remainingRewards (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.rewardPostfix (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.showFlagTooltipBottom (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.styleID (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.tooltips (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.vehicle (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event_controller.MarathonEvent.vehicleID (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getDateTimeText (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getIcons (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getIconsResource (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getLabelObject (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getResouce (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getTitleMakeTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltipString (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltips (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._getVehiclePreviewBodyString (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager._initialize (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDisabledData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDiscountData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnEnabledData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getEmptyTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlagTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleNotStartedTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.Notifiable — DECLARES_METHOD → gui.marathon.marathon_event_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable — DECLARES_METHOD → gui.marathon.marathon_event_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable — DECLARES_METHOD → gui.marathon.marathon_event_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable — DECLARES_METHOD → gui.marathon.marathon_event_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable — DECLARES_METHOD → gui.marathon.marathon_event_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.PeriodicNotifier — DECLARES_METHOD → gui.marathon.marathon_event_controller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.marathon.marathon_event_controller.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.marathon.marathon_event_controller.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.marathon.marathon_event_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.marathon.marathon_event_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:53Z | runtime_introspection | Read-only REPL inventory: 200 symbols and 199 relationships.
