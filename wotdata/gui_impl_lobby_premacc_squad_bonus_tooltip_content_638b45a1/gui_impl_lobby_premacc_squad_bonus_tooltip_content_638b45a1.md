# gui.impl.lobby.premacc.squad_bonus_tooltip_content runtime API

- Module: gui.impl.lobby.premacc.squad_bonus_tooltip_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:08Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### gui.impl.lobby.premacc.squad_bonus_tooltip_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BonusState", 
    "IEventsCache", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "R", 
    "SquadBonusTooltipContent", 
    "SquadBonusTooltipContentModel", 
    "SquadBonusTooltipType", 
    "ViewImpl", 
    "ViewSettings", 
    "_floatToPercents", 
    "_getHeaderInfoTooltipType", 
    "dependency"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.BonusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache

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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext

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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleType", 
      "bonusState"
    ], 
    "code_flags": 79, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/premacc/squad_bonus_tooltip_content.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBattleType", 
    "getCreditsBonusWithPremium", 
    "getCreditsBonusWithoutPremium", 
    "getExperienceBonus", 
    "getType", 
    "setBattleType", 
    "setCreditsBonusWithPremium", 
    "setCreditsBonusWithoutPremium", 
    "setExperienceBonus", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithoutPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getExperienceBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithoutPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setExperienceBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/squad_bonus_tooltip_content_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "SIMPLE", 
    "SIMPLEWITHBONUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl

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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings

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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings", 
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

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content._floatToPercents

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/premacc/squad_bonus_tooltip_content.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content._getHeaderInfoTooltipType

- Kind: function
- Signature: (bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/premacc/squad_bonus_tooltip_content.py", 
    "first_line": 18, 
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

- gui.impl.lobby.premacc.squad_bonus_tooltip_content.BonusState — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithoutPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getExperienceBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithoutPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setExperienceBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_METHOD → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:08Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 137 relationships.
