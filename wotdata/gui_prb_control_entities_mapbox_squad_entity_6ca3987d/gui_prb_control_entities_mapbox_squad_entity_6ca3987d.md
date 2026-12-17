# gui.prb_control.entities.mapbox.squad.entity runtime API

- Module: gui.prb_control.entities.mapbox.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:27Z
- Symbols: 486
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.mapbox.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BalancedSquadDynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "ILobbyContext", 
    "IMapboxController", 
    "MapboxScheduler", 
    "MapboxSquadActionsHandler", 
    "MapboxSquadActionsValidator", 
    "MapboxSquadEntity", 
    "MapboxSquadEntryPoint", 
    "MapboxVehiclesWatcher", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "SquadSettingsCtx", 
    "Vehicle", 
    "account_helpers", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "prequeue_storage_getter"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractSettings", 
    "_getVehicleLevels"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache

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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache"
}

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache"
}

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache"
}

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache"
}

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache", 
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

### gui.prb_control.entities.mapbox.squad.entity.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IEventsCache"
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext"
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext"
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MapboxScheduler__mapboxController", 
    "_MapboxScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler._MapboxScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/scheduler.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/scheduler.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/scheduler.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_MapboxSquadEntity__eventsCache", 
    "_MapboxSquadEntity__lobbyContext", 
    "_MapboxSquadEntity__mapboxCtrl", 
    "_MapboxSquadEntity__onVehicleClientStateChanged", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_showUnitActionNames", 
    "_vehicleStateCondition", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "leave", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_MapboxVehiclesWatcher__itemsCache", 
    "_MapboxVehiclesWatcher__lobbyContext", 
    "_MapboxVehiclesWatcher__mapboxCtrl", 
    "_MapboxVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/pre_queue/vehicles_watcher.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.entities.mapbox.squad.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "meta", 
      "callback", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

### gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/ctx.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/ctx.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/ctx.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.first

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

### gui.prb_control.entities.mapbox.squad.entity.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.prb_control.entities.mapbox.squad.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.prb_control.entities.mapbox.squad.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler._MapboxScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsHandler — INHERITS → gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity — INHERITS → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.entity.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.squad.entity.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.squad.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:27Z | runtime_introspection | Read-only REPL inventory: 486 symbols and 487 relationships.
