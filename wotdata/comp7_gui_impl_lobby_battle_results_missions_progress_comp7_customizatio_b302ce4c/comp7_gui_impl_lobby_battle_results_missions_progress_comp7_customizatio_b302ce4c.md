# comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress runtime API

- Module: comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:34Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "Comp7CustomizationProgressPresenter", 
    "Comp7CustomizationQuestProgressModel", 
    "Comp7CustomizationQuestsProgressModel", 
    "Comp7WeeklyQuestPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "ViewComponent", 
    "absolute_import", 
    "conditions", 
    "createTooltipData", 
    "dependency", 
    "first", 
    "getBattleResults", 
    "getComp7ProgressionStyle", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter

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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__createModel

- Kind: method
- Signature: (self, quest, pCur, pPrev, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getCustomizationData

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getEarnedPoints

- Kind: method
- Signature: (self, data, pCur, pPrev, isCompleted, totalProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getCustomizationIconKey", 
    "getCustomizationId", 
    "getDescription", 
    "getEarned", 
    "getIconKey", 
    "getIsCompleted", 
    "getProgressionLevel", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setCustomizationIconKey", 
    "setCustomizationId", 
    "setDescription", 
    "setEarned", 
    "setIconKey", 
    "setIsCompleted", 
    "setProgressionLevel", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getCustomizationIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getCustomizationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setCustomizationIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setCustomizationId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCustomizationQuests", 
    "getCustomizationQuestsType", 
    "setCustomizationQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quests_progress_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel.getCustomizationQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quests_progress_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel.getCustomizationQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quests_progress_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel.setCustomizationQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quests_progress_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache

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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.TOOLTIPS_CONSTANTS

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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.createTooltipData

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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.first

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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.getBattleResults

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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.getComp7ProgressionStyle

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

- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__createModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getCustomizationData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getCustomizationIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getCustomizationId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getEarned (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getIsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getProgressionLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.getTotalProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setCustomizationIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setCustomizationId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setEarned (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setIsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setProgressionLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel.setTotalProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel.getCustomizationQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel.getCustomizationQuestsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel.setCustomizationQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7CustomizationQuestsProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.Comp7WeeklyQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext._make (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.context (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.level (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_customization_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:34Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 140 relationships.
