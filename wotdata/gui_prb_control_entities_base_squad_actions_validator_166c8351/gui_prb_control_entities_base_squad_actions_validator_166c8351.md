# gui.prb_control.entities.base.squad.actions_validator runtime API

- Module: gui.prb_control.entities.base.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:59Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseActionsValidator", 
    "IEventsCache", 
    "SquadActionsValidator", 
    "SquadBalanceValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitActionsValidator", 
    "UnitVehiclesValidator", 
    "VEHICLE_CLASS_INDICES", 
    "ValidationResult", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "unit_items"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache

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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache", 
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

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "eventsCache"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getLevelsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getPlayerValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getSlotsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getStateValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getVehiclesValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.validateStateToStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_getVehiclesInfo", 
    "_isCheckForRent", 
    "_isValidMode", 
    "_isVehicleSuitableForMode", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isCheckForRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isValidMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.squad.actions_validator.findFirst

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

### gui.prb_control.entities.base.squad.actions_validator.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getItemAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRentAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.start (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.stop (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isStarted (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.prefetcher (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.questsProgress (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.IEventsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isCheckForRent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isValidMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.actions_validator — IMPORTS → gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:59Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 99 relationships.
