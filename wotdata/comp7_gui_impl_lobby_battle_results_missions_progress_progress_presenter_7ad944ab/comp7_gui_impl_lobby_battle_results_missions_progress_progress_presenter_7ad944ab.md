# comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers runtime API

- Module: comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:37Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CommonBattleQuestsProgressPresenter", 
    "Comp7CustomizationProgressPresenter", 
    "Comp7WeeklyMissionsProgressPresenter", 
    "IEventsCache", 
    "NewModuleVehicleProgressPresenter", 
    "absolute_import", 
    "collectProgressionPresenters", 
    "comp7CommonBattleQuestsProgressFilter", 
    "comp7CustomizationQuestsProgressFilter", 
    "comp7VehicleProgressFilter", 
    "comp7WeeklyQuestsProgressFilter", 
    "dependency", 
    "getComp7ProgressionCategoriesPresenters"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_CommonBattleQuestsProgressPresenter__createModel", 
    "_CommonBattleQuestsProgressPresenter__eventsCache", 
    "_CommonBattleQuestsProgressPresenter__getTooltipData", 
    "_CommonBattleQuestsProgressPresenter__onEventsUpdate", 
    "_CommonBattleQuestsProgressPresenter__onNavigate", 
    "_CommonBattleQuestsProgressPresenter__setQuestNavigationStatus", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel

- Kind: method
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus

- Kind: method
- Signature: (self, quest, questModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quest", 
      "questModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/common_battle_quests_progress.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7CustomizationProgressPresenter__createModel", 
    "_Comp7CustomizationProgressPresenter__eventsCache", 
    "_Comp7CustomizationProgressPresenter__getCustomizationData", 
    "_Comp7CustomizationProgressPresenter__getEarnedPoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_updateModel", 
    "createToolTip", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__createModel

- Kind: method
- Signature: (self, quest, pCur, pPrev, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quest", 
      "pCur", 
      "pPrev", 
      "isCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getCustomizationData

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getEarnedPoints

- Kind: method
- Signature: (self, data, pCur, pPrev, isCompleted, totalProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "data", 
      "pCur", 
      "pPrev", 
      "isCompleted", 
      "totalProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_customization_progress.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Comp7WeeklyMissionsProgressPresenter__comp7WeeklyQuestsCtrl", 
    "_Comp7WeeklyMissionsProgressPresenter__getEarnedPoints", 
    "_Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount", 
    "_Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest", 
    "_Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress", 
    "_Comp7WeeklyMissionsProgressPresenter__packBonuses", 
    "_Comp7WeeklyMissionsProgressPresenter__packQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints

- Kind: method
- Signature: (self, data, pCur, pPrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "pCur", 
      "pPrev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest

- Kind: method
- Signature: (self, currentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress

- Kind: method
- Signature: (self, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses

- Kind: method
- Signature: (self, model, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel

- Kind: method
- Signature: (self, quest, pCur, pPrev, reset, complete, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "quest", 
      "pCur", 
      "pPrev", 
      "reset", 
      "complete", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel

- Kind: method
- Signature: (self, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips

- Kind: method
- Signature: (self, qID, packedBonuses, packedTooltips)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "qID", 
      "packedBonuses", 
      "packedTooltips"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/comp7_weekly_missions_progress.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache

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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_NewModuleVehicleProgressPresenter__createUnlockModule", 
    "_NewModuleVehicleProgressPresenter__createUnlockVehicle", 
    "_NewModuleVehicleProgressPresenter__onNavigate", 
    "_NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "finalize", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule

- Kind: method
- Signature: (self, item, unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "unlockProps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle

- Kind: method
- Signature: (self, item, unlockProps, avgBattlesTillUnlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "unlockProps", 
      "avgBattlesTillUnlock"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.collectProgressionPresenters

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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7CommonBattleQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "allCommonQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7CustomizationQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "allCommonQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7VehicleProgressFilter

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7WeeklyQuestsProgressFilter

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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.getComp7ProgressionCategoriesPresenters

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

- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__createModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getCustomizationData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:37Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 122 relationships.
