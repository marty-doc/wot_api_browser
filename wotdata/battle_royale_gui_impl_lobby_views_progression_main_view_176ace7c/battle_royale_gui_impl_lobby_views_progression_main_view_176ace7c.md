# battle_royale.gui.impl.lobby.views.progression_main_view runtime API

- Module: battle_royale.gui.impl.lobby.views.progression_main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:55Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.progression_main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleRoyaleProgressionMainView", 
    "BattleRoyaleProgressionWindow", 
    "ExtendedTextTooltip", 
    "GENERAL_SOUND_SPACE", 
    "LeaderboardRewardTooltipView", 
    "MainViews", 
    "ProgressionMainViewModel", 
    "ProgressionView", 
    "R", 
    "SubModelPresenter", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleRoyaleProgressionMainView__loadersMap", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "loadProgression", 
    "switchSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView._BattleRoyaleProgressionMainView__loadersMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_main_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_main_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_main_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_main_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.currentPresenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.loadProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_main_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.switchSubView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_main_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionWindow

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

### battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.GENERAL_SOUND_SPACE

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

### battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "battleRoyale", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/leaderboard_reward_tooltip_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.MainViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getProgressionModelType", 
    "getViewType", 
    "progressionModel", 
    "setViewType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.getProgressionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.getViewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.progressionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.setViewType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ProgressionView__bonuses", 
    "_ProgressionView__markAsVisited", 
    "_ProgressionView__notifier", 
    "_ProgressionView__onClose", 
    "_ProgressionView__onPollServerTime", 
    "_ProgressionView__onSyncCompleted", 
    "_ProgressionView__restartNotifier", 
    "_ProgressionView__setBattleQuestTimeLeft", 
    "_ProgressionView__stopNotification", 
    "_ProgressionView__tooltipData", 
    "_ProgressionView__updateBattleQuestsCards", 
    "_ProgressionView__updateBattleQuestsIfNeeded", 
    "_ProgressionView__updateMissionVisitedArray", 
    "_ProgressionView__updateModel", 
    "_ProgressionView__updateProgression", 
    "_ProgressionView__updateProgressionPoints", 
    "_ProgressionView__updateQuestTimer", 
    "_UPDATE_TIMER_DELAY", 
    "_getEvents", 
    "battleRoyale", 
    "brProgression", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "finalize", 
    "getParentWindow", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__markAsVisited

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__restartNotifier

- Kind: method
- Signature: (self, updateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateTime"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__setBattleQuestTimeLeft

- Kind: method
- Signature: (self, battleQuestsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleQuestsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsCards

- Kind: method
- Signature: (self, battleQuestsModel, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleQuestsModel", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsIfNeeded

- Kind: method
- Signature: (self, battleQuestsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleQuestsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateMissionVisitedArray

- Kind: method
- Signature: (self, missionVisitedArray, questsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionVisitedArray", 
      "questsIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateProgression

- Kind: method
- Signature: (self, data, pointsData, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "pointsData", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateProgressionPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateQuestTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl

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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings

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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings", 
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

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.progression_main_view.viewvalues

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

- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.loadProgression (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.switchSubView (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView._BattleRoyaleProgressionMainView__loadersMap (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.currentPresenter (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionMainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.BattleRoyaleProgressionWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.LeaderboardRewardTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.MainViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.getProgressionModelType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.getViewType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.setViewType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel.progressionModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__markAsVisited (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__onClose (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__onPollServerTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__onSyncCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__restartNotifier (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__setBattleQuestTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__stopNotification (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsCards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsIfNeeded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateMissionVisitedArray (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateProgression (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateProgressionPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._ProgressionView__updateQuestTimer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.getParentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.getTooltipData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ProgressionView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter.parentView (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onClosed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl._onMinimize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.cascade (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.center (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.move (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.area (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl.windowModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_main_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_main_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.progression_main_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:55Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 98 relationships.
