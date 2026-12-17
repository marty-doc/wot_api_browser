# comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:04Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Comp7LightProgressionQuestsPresenter", 
    "IEventsCache", 
    "absolute_import", 
    "collectProgressionPresenters", 
    "comp7LightProgressionQuestsOnlyFilter", 
    "dependency", 
    "getComp7LightProgressionCategoriesPresenters"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7LightProgressionQuestsPresenter__createModel", 
    "_Comp7LightProgressionQuestsPresenter__getTooltipData", 
    "_Comp7LightProgressionQuestsPresenter__onNavigate", 
    "_PLUGIN_PATH", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel

- Kind: method
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "event", 
      "pCur", 
      "pPrev", 
      "isCompleted", 
      "questTokensConvertion", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache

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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.collectProgressionPresenters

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
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7LightProgressionQuestsOnlyFilter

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

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.getComp7LightProgressionCategoriesPresenters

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateProgress (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getPathToResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getViewAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:04Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 73 relationships.
