# gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view runtime API

- Module: gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:15Z
- Symbols: 572
- Resources: 0

## Runtime symbols

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BigWorld", 
    "BrokenPromiseError", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISeniorityAwardsController", 
    "LobbyNotificationWindow", 
    "R", 
    "ROLE_TYPE", 
    "SELECT_REWARD_TIMEOUT", 
    "SENIORITY_REWARD_SOUND_SPACE", 
    "SeniorityAwardsTooltip", 
    "SeniorityAwardsTooltipConstants", 
    "SeniorityAwardsVehicleModel", 
    "SeniorityAwardsVehiclesViewModel", 
    "SeniorityRewardVehiclesView", 
    "SeniorityRewardVehiclesWindow", 
    "ShopOnOpenState", 
    "TOOLTIPS_CONSTANTS", 
    "TimeoutError", 
    "Vehicle", 
    "VehicleRolesTooltipView", 
    "VehicleSelectionErrorNotificationsLogger", 
    "VehicleSelectionState", 
    "VehiclesForSelectionState", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewState", 
    "Waiting", 
    "WindowLayer", 
    "_SENIORITY_VEHICLES_ORDER", 
    "_logger", 
    "_sortVehiclesDict", 
    "_vehiclesSortOrder", 
    "absolute_import", 
    "backport", 
    "collectSeniorityVehicleViewClass", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "fillVehicleModel", 
    "getPlayerSeniorityAwardsUrl", 
    "getRewardCategoryForUI", 
    "getRewardTooltipContent", 
    "getSeniorityAwardsVehicles", 
    "getVehicleCD", 
    "isWelcomeScreenNeeded", 
    "logging", 
    "markWelcomeScreenShown", 
    "removeNationFromTechName", 
    "showShop", 
    "showVehicleSelectionMultipleTokensError", 
    "showVehicleSelectionTimeoutError", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SELECT_REWARD_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SENIORITY_REWARD_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SeniorityAwardsTooltip__seniorityAwardsCtrl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip._onLoading

- Kind: method
- Signature: (self, category, maxCategory, years)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "maxCategory", 
      "years"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/tooltip/seniority_awards_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TOOLTIP_VEHICLE_REWARD", 
    "TOOLTIP_VEHICLE_ROLES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_constants.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getVehicleId", 
    "setDescription", 
    "setVehicleId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicle_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicle_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicle_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicle_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicle_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getAvailableRewardsCount", 
    "getCategory", 
    "getIsInitialFlow", 
    "getIsOtgRewardsAvailable", 
    "getMaxCategory", 
    "getShopOnOpenState", 
    "getShowWelcomeScreen", 
    "getSpecialCurrencyCount", 
    "getVehicles", 
    "getVehiclesType", 
    "getViewState", 
    "getYears", 
    "onClose", 
    "onGoToHangar", 
    "onMoreRewards", 
    "onSelectVehicleReward", 
    "onShopBtnClick", 
    "setAvailableRewardsCount", 
    "setCategory", 
    "setIsInitialFlow", 
    "setIsOtgRewardsAvailable", 
    "setMaxCategory", 
    "setShopOnOpenState", 
    "setShowWelcomeScreen", 
    "setSpecialCurrencyCount", 
    "setVehicles", 
    "setViewState", 
    "setYears"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsInitialFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getMaxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShopOnOpenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getYears

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsInitialFlow

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setMaxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShopOnOpenState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setViewState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setYears

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_SeniorityRewardVehiclesView__eventsCache", 
    "_SeniorityRewardVehiclesView__getBackportTooltipData", 
    "_SeniorityRewardVehiclesView__getShopOnOpenState", 
    "_SeniorityRewardVehiclesView__handleOnClose", 
    "_SeniorityRewardVehiclesView__handleOnMoreRewards", 
    "_SeniorityRewardVehiclesView__handleOnSelectVehicleReward", 
    "_SeniorityRewardVehiclesView__handleShowHangar", 
    "_SeniorityRewardVehiclesView__hideWaiting", 
    "_SeniorityRewardVehiclesView__itemsCache", 
    "_SeniorityRewardVehiclesView__lobbyContext", 
    "_SeniorityRewardVehiclesView__needBlockShopTransition", 
    "_SeniorityRewardVehiclesView__onQuestsReceived", 
    "_SeniorityRewardVehiclesView__onSettingsChange", 
    "_SeniorityRewardVehiclesView__onShopBtnClick", 
    "_SeniorityRewardVehiclesView__onVehicleForSelectionChanged", 
    "_SeniorityRewardVehiclesView__onVehicleSelectionChanged", 
    "_SeniorityRewardVehiclesView__selectVehicleReward", 
    "_SeniorityRewardVehiclesView__seniorityAwardsCtrl", 
    "_SeniorityRewardVehiclesView__setAvailableVehicles", 
    "_SeniorityRewardVehiclesView__setCurrency", 
    "_SeniorityRewardVehiclesView__setRewards", 
    "_SeniorityRewardVehiclesView__showWaiting", 
    "_SeniorityRewardVehiclesView__updateModelAfterSelection", 
    "_SeniorityRewardVehiclesView__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getIsInitialFlow", 
    "_getIsOtgRewardsAvailable", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getBackportTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getShopOnOpenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnMoreRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnSelectVehicleReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleShowHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__hideWaiting

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__needBlockShopTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onQuestsReceived

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onShopBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleForSelectionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleSelectionChanged

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__selectVehicleReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setAvailableVehicles

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setCurrency

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setRewards

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__showWaiting

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateModelAfterSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsInitialFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicles", 
      "category", 
      "isInitialFlow"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ShopOnOpenState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TimeoutError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView._onLoading

- Kind: method
- Signature: (self, vehicleCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/vehicle_role_descr_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handleMultipleTokensError", 
    "handleTimeoutError"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger.handleTimeoutError

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HAS_CLIENT_TOKENS", 
    "RECEIVED", 
    "SELECTION_FAILED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_CHANGED", 
    "VEHICLES_CHANGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SELECTION", 
    "VIEW_REWARD", 
    "VIEW_REWARD_AFTER_SELECTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting", 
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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.WindowLayer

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view._logger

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view._sortVehiclesDict

- Kind: function
- Signature: (vehDictItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDictItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view._vehiclesSortOrder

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.collectSeniorityVehicleViewClass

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getPlayerSeniorityAwardsUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getRewardCategoryForUI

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getRewardTooltipContent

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getSeniorityAwardsVehicles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehiclesRewards", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/rewards_helper.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getVehicleCD

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.isWelcomeScreenNeeded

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.markWelcomeScreenShown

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.removeNationFromTechName

- Kind: function
- Signature: (string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "string"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.showShop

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.showVehicleSelectionMultipleTokensError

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.showVehicleSelectionTimeoutError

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
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.wg_async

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

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.wg_await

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

- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.set (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope.destroy (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope.registerObject (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.getVehicleId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.setVehicleId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsInitialFlow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getViewState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsInitialFlow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setViewState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnMoreRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnSelectVehicleReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleShowHangar (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__hideWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onQuestsReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onShopBtnClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleForSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__selectVehicleReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setAvailableVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setCurrency (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__showWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateModelAfterSelection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsInitialFlow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__needBlockShopTransition (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ShopOnOpenState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TimeoutError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger.handleTimeoutError (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — DECLARES_METHOD → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:15Z | runtime_introspection | Read-only REPL inventory: 572 symbols and 559 relationships.
