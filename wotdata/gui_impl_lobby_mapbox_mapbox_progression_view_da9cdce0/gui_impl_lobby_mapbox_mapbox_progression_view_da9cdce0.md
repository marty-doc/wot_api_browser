# gui.impl.lobby.mapbox.mapbox_progression_view runtime API

- Module: gui.impl.lobby.mapbox.mapbox_progression_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:01Z
- Symbols: 251
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mapbox.mapbox_progression_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "IEventsCache", 
    "IGuiLoader", 
    "IMapboxController", 
    "InjectComponentAdaptor", 
    "MapModel", 
    "MapboxProgressionModel", 
    "MapboxProgressionView", 
    "MapboxProgressionsComponent", 
    "MissionsMapboxViewMeta", 
    "PeriodicNotifier", 
    "ProgressionRewardModel", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SPECIAL_CARDS", 
    "SelectorBattleTypesUtils", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "Waiting", 
    "WindowLayer", 
    "WindowStatus", 
    "_logger", 
    "dependency", 
    "g_prbCtrlEvents", 
    "getMapboxBonusPacker", 
    "getMapboxRewardTooltip", 
    "getTillTimeByResource", 
    "logging", 
    "packMapboxRewardModelAndTooltip", 
    "prepareProgressionData", 
    "showBrowserOverlayView", 
    "showHangar", 
    "showMapboxIntro", 
    "time_utils", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache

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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController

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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIsBubble", 
    "getIsSpecial", 
    "getMapBattles", 
    "getMapBattlesPlayed", 
    "getMapName", 
    "getMapSurveyPassed", 
    "getRating", 
    "setIsBubble", 
    "setIsSpecial", 
    "setMapBattles", 
    "setMapBattlesPlayed", 
    "setMapName", 
    "setMapSurveyPassed", 
    "setRating"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsSpecial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapSurveyPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsBubble

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsSpecial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattlesPlayed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapSurveyPassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setRating

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "getEndEvent", 
    "getHasInfoPage", 
    "getIsDataSynced", 
    "getIsError", 
    "getIsMapboxModeSelected", 
    "getIsOverlapped", 
    "getMaps", 
    "getPrevTotalBattlesPlayed", 
    "getProgressionRewards", 
    "getRating", 
    "getStartEvent", 
    "getTimeTillProgressionRestart", 
    "getTotalBattles", 
    "getTotalBattlesPlayed", 
    "onAnimationEnded", 
    "onClose", 
    "onRemoveBubble", 
    "onSelectMapboxBattle", 
    "onShowInfo", 
    "onShowSurvey", 
    "setEndEvent", 
    "setHasInfoPage", 
    "setIsDataSynced", 
    "setIsError", 
    "setIsMapboxModeSelected", 
    "setIsOverlapped", 
    "setMaps", 
    "setPrevTotalBattlesPlayed", 
    "setProgressionRewards", 
    "setRating", 
    "setStartEvent", 
    "setTimeTillProgressionRestart", 
    "setTotalBattles", 
    "setTotalBattlesPlayed"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getEndEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getHasInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsDataSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsMapboxModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getMaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getPrevTotalBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getProgressionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getStartEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTimeTillProgressionRestart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setEndEvent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setHasInfoPage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsDataSynced

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsMapboxModeSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsOverlapped

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setMaps

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setPrevTotalBattlesPlayed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setProgressionRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setRating

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setStartEvent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTimeTillProgressionRestart

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattlesPlayed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/mapbox_progression_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_MapboxProgressionView__addListeners", 
    "_MapboxProgressionView__doRemoveBubble", 
    "_MapboxProgressionView__eventsCache", 
    "_MapboxProgressionView__fillMaps", 
    "_MapboxProgressionView__getDeltaTime", 
    "_MapboxProgressionView__getInfoPageUrl", 
    "_MapboxProgressionView__gui", 
    "_MapboxProgressionView__mapboxController", 
    "_MapboxProgressionView__notifier", 
    "_MapboxProgressionView__onAnimationEnded", 
    "_MapboxProgressionView__onClose", 
    "_MapboxProgressionView__onPreQueueJoined", 
    "_MapboxProgressionView__onProgressionDataUpdated", 
    "_MapboxProgressionView__onRemoveBubble", 
    "_MapboxProgressionView__onSelectMapboxBattle", 
    "_MapboxProgressionView__onSettingsUpdated", 
    "_MapboxProgressionView__onShowInfo", 
    "_MapboxProgressionView__onShowSurvey", 
    "_MapboxProgressionView__onSurveyCompleted", 
    "_MapboxProgressionView__onWindowStatusChanged", 
    "_MapboxProgressionView__packRewards", 
    "_MapboxProgressionView__removeListeners", 
    "_MapboxProgressionView__setErrorStatus", 
    "_MapboxProgressionView__showViewCallback", 
    "_MapboxProgressionView__tooltips", 
    "_MapboxProgressionView__updateProgressionAlert", 
    "_MapboxProgressionView__updateProgressionData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__doRemoveBubble

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__fillMaps

- Kind: method
- Signature: (self, model, progressionData, actualSeason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "progressionData", 
      "actualSeason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getInfoPageUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onAnimationEnded

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onPreQueueJoined

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onProgressionDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onRemoveBubble

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSelectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSettingsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowSurvey

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSurveyCompleted

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onWindowStatusChanged

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__packRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rewards", 
      "packer", 
      "rewardModelsList", 
      "tooltipsList"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__setErrorStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionAlert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._initialize

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeInjectView", 
    "markVisited"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent.markVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta.as_showViewS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsMapboxViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier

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

### gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getNumBattles", 
    "getRewards", 
    "getRewardsType", 
    "setNumBattles", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/progression_reward_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getNumBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/progression_reward_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/progression_reward_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/progression_reward_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setNumBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/progression_reward_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/progression_reward_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.QUEUE_TYPE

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

### gui.impl.lobby.mapbox.mapbox_progression_view.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl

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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings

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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings", 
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

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view._logger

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

### gui.impl.lobby.mapbox.mapbox_progression_view.getMapboxBonusPacker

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
    "filename": "scripts/client/gui/mapbox/mapbox_bonus_packers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.getMapboxRewardTooltip

- Kind: function
- Signature: (event, tooltipData, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "event", 
      "tooltipData", 
      "parentWindow"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_helpers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.getTillTimeByResource

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "seconds", 
      "resource", 
      "useMinutesRoundUp", 
      "removeLeadingZeros", 
      "useHoursRoundUp"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.packMapboxRewardModelAndTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "rewardsList", 
      "bonusList", 
      "packer", 
      "numBattles", 
      "tooltipsList"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_bonus_packers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.prepareProgressionData

- Kind: function
- Signature: (mapsData, validMaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mapsData", 
      "validMaps"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.showBrowserOverlayView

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.showMapboxIntro

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.mapbox_progression_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isActive (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showSurvey (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.surveyManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapName (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapSurveyPassed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsSpecial (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapName (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapSurveyPassed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getEndEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getHasInfoPage (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsDataSynced (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsError (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsMapboxModeSelected (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsOverlapped (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getMaps (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getPrevTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getProgressionRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getStartEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTimeTillProgressionRestart (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setEndEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setHasInfoPage (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsDataSynced (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsError (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsMapboxModeSelected (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsOverlapped (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setMaps (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setPrevTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setProgressionRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setStartEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTimeTillProgressionRestart (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__addListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__doRemoveBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__fillMaps (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getDeltaTime (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getInfoPageUrl (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onAnimationEnded (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onClose (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onPreQueueJoined (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onProgressionDataUpdated (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onRemoveBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSelectMapboxBattle (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSettingsUpdated (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowInfo (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowSurvey (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSurveyCompleted (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__packRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__setErrorStatus (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionAlert (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionData (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._finalize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent.markVisited (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent — INHERITS → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta.as_showViewS (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getNumBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setNumBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — DECLARES_METHOD → gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.mapbox.mapbox_progression_view — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:01Z | runtime_introspection | Read-only REPL inventory: 251 symbols and 247 relationships.
