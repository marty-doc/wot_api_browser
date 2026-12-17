# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:00Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleRoyaleOverlapCtrlMixin", 
    "BattleRoyaleProgressionPresenter", 
    "IBRProgressionOnTokensController", 
    "ProgressionModel", 
    "ProgressionStatus", 
    "ProgressionWidgetTooltipView", 
    "R", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "setEventInfo", 
    "showProgressionView"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleProgressionPresenter__brProgression", 
    "_BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted", 
    "_BattleRoyaleProgressionPresenter__onShowProgressionClick", 
    "_BattleRoyaleProgressionPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getCurPoints", 
    "getEventInfoType", 
    "getIsCompleted", 
    "getLeaderBoardType", 
    "getPrevPoints", 
    "getPrevStage", 
    "getPrevStagePoints", 
    "getPrevStageProgress", 
    "getStage", 
    "getStagePoints", 
    "getStageProgress", 
    "getStatus", 
    "getTimeTillEnd", 
    "leaderBoard", 
    "onProgressionAnimationCompleted", 
    "setCurPoints", 
    "setIsCompleted", 
    "setPrevPoints", 
    "setPrevStage", 
    "setPrevStagePoints", 
    "setPrevStageProgress", 
    "setStage", 
    "setStagePoints", 
    "setStageProgress", 
    "setStatus", 
    "setTimeTillEnd", 
    "showProgression"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getLeaderBoardType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStagePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStageProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStagePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStageProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getTimeTillEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.leaderBoard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setCurPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStagePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStageProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStagePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStageProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setTimeTillEnd

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/widget/progression_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ProgressionWidgetTooltipView__battleRoyale", 
    "_ProgressionWidgetTooltipView__brProgression", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/progression_widget_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.setEventInfo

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.showProgressionView

- Kind: function
- Signature: (activeTab=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "activeTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/shared/event_dispatcher.py", 
    "first_line": 45, 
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

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.BattleRoyaleProgressionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getIsCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getLeaderBoardType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getPrevStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.getTimeTillEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setIsCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setPrevStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.setTimeTillEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel.leaderBoard (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ProgressionWidgetTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.progression_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:00Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 85 relationships.
