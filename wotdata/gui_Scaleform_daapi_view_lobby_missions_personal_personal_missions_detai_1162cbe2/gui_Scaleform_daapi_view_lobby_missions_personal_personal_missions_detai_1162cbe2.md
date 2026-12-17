# gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:25Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GLOBAL_FLAG", 
    "IEventsCache", 
    "ILobbyContext", 
    "LobbySubView", 
    "PM_BRANCH", 
    "PM_SUIT_OP_PLUGIN_ERR_RESPONSE", 
    "PM_SWITCHES", 
    "PersonalMissionDetailsContainerView", 
    "PersonalMissionDetailsContainerViewMeta", 
    "PersonalMissionsEvent", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "events", 
    "getDetailedMissionData", 
    "getMapRegionTooltipData", 
    "getTutorialGlobalStorage", 
    "isBranchesStarted", 
    "isSuitableBranchForPawn", 
    "logging", 
    "methodcaller", 
    "quests_proc", 
    "switchCampaign", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.GLOBAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_BRANCH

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_SUIT_OP_PLUGIN_ERR_RESPONSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PersonalMissionDetailsContainerView__getQuests", 
    "_PersonalMissionDetailsContainerView__handleDetailsClose", 
    "_PersonalMissionDetailsContainerView__setData", 
    "_PersonalMissionDetailsContainerView__setMayPawnForQuest", 
    "_discardMission", 
    "_dispose", 
    "_eventsCache", 
    "_initialize", 
    "_invalidate", 
    "_lobbyCtx", 
    "_onProgressUpdated", 
    "_onSettingsChanged", 
    "_pauseMission", 
    "_pawnMission", 
    "_populate", 
    "_processMission", 
    "_selectMission", 
    "changePage", 
    "closeView", 
    "discardMission", 
    "obtainAward", 
    "onPauseClick", 
    "requestMissionData", 
    "retryMission", 
    "startMission", 
    "useSheet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.PersonalMissionDetailsContainerViewMeta.PersonalMissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__handleDetailsClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setMayPawnForQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._discardMission

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onProgressUpdated

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pauseMission

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pawnMission

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._processMission

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._selectMission

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.changePage

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.discardMission

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.obtainAward

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.onPauseClick

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.requestMissionData

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.retryMission

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.startMission

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.useSheet

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "discardMission", 
    "obtainAward", 
    "onPauseClick", 
    "retryMission", 
    "startMission", 
    "useSheet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.discardMission

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionDetailsContainerViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.obtainAward

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionDetailsContainerViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.onPauseClick

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionDetailsContainerViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.retryMission

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionDetailsContainerViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.startMission

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionDetailsContainerViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.useSheet

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionDetailsContainerViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NEXT_QUEST_SELECTED", 
    "ON_AWARD_SCEEN_CLOSE", 
    "ON_AWARD_SCEEN_OPEN", 
    "ON_DETAILS_VIEW_CLOSE", 
    "ON_DETAILS_VIEW_OPEN", 
    "UPDATE_AWARD_SCREEN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view._logger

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.getDetailedMissionData

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/missions_helper.py", 
    "first_line": 2082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.getMapRegionTooltipData

- Kind: function
- Signature: (state, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/missions_helper.py", 
    "first_line": 2134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.getTutorialGlobalStorage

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
    "filename": "scripts/client/gui/shared/tutorial_helper.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.isBranchesStarted

- Kind: function
- Signature: (*branches)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/missions_helper.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.isSuitableBranchForPawn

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.methodcaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

methodcaller(name, ...) --> methodcaller object

Return a callable object that calls the given method on its operand.
After f = methodcaller('name'), the call f(r) returns r.name().
After g = methodcaller('name', 'date', foo=1), the call g(r) returns
r.name('date', foo=1).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.switchCampaign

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
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.GLOBAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.discardMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.obtainAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.onPauseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.retryMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.startMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.useSheet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__handleDetailsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setMayPawnForQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._discardMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pauseMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pawnMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._processMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._selectMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.changePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.discardMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.obtainAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.onPauseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.requestMissionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.retryMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.startMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.useSheet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView — INHERITS → gui.Scaleform.daapi.view.meta.PersonalMissionDetailsContainerViewMeta.PersonalMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.methodcaller — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — IMPORTS → gui.shared.gui_items.processors.quests (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:25Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 139 relationships.
