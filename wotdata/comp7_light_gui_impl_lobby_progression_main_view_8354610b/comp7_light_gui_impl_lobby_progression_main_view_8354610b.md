# comp7_light.gui.impl.lobby.progression_main_view runtime API

- Module: comp7_light.gui.impl.lobby.progression_main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:16Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.progression_main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GENERAL_SOUND_SPACE", 
    "LeaderboardRewardTooltipView", 
    "LobbyWindow", 
    "MainViews", 
    "ProgressionMainView", 
    "ProgressionMainViewModel", 
    "ProgressionView", 
    "ProgressionViewWindow", 
    "R", 
    "SubModelPresenter", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.GENERAL_SOUND_SPACE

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

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LeaderboardRewardTooltipView__comp7LightController", 
    "_LeaderboardRewardTooltipView__state", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/leaderboard_reward_tooltip.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/leaderboard_reward_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView"
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow", 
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
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.MainViews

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

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionMainView__loadersMap", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._ProgressionMainView__loadersMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.currentPresenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.loadProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.switchSubView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel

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

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression/progression_main_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getProgressionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression/progression_main_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getViewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression/progression_main_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.progressionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel"
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.setViewType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/progression/progression_main_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ProgressionView__bonuses", 
    "_ProgressionView__comp7LightController", 
    "_ProgressionView__comp7LightProgressionController", 
    "_ProgressionView__eventsCache", 
    "_ProgressionView__markAsVisited", 
    "_ProgressionView__onAboutClicked", 
    "_ProgressionView__onClose", 
    "_ProgressionView__onSyncCompleted", 
    "_ProgressionView__tooltipData", 
    "_ProgressionView__updateBattleQuestsCards", 
    "_ProgressionView__updateMissionVisitedArray", 
    "_ProgressionView__updateModel", 
    "_ProgressionView__updateProgression", 
    "_ProgressionView__updateProgressionPoints", 
    "_ProgressionView__updateSchedule", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__markAsVisited

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onAboutClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsCards

- Kind: method
- Signature: (self, battleQuestsModel, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleQuestsModel", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateMissionVisitedArray

- Kind: method
- Signature: (self, missionVisitedArray, questsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionVisitedArray", 
      "questsIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgression

- Kind: method
- Signature: (self, data, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgressionPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateSchedule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionViewWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter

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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter", 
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

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewFlags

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

### comp7_light.gui.impl.lobby.progression_main_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewFlags", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl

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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings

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

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings", 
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

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

### comp7_light.gui.impl.lobby.progression_main_view.WindowFlags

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

### comp7_light.gui.impl.lobby.progression_main_view.viewvalues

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

- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._getParent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow.getInstances (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.MainViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getProgressionModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getViewType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.setViewType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.progressionModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.loadProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.switchSubView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._ProgressionMainView__loadersMap (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.currentPresenter (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionViewWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__markAsVisited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onAboutClicked (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onSyncCompleted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsCards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateMissionVisitedArray (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgressionPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateSchedule (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getParentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.parentView (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewFlags — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewFlags.getViewType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.flags (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.layoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.model (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.proxy (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.progression_main_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:16Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 88 relationships.
