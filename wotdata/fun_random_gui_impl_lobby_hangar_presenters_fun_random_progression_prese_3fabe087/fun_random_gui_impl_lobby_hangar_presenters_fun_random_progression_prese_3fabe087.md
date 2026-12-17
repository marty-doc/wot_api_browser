# fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter runtime API

- Module: fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:54Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FunProgressionWatcher", 
    "FunRandomOverlapCtrlMixin", 
    "FunRandomProgressionEntryPointModel", 
    "FunRandomProgressionPresenter", 
    "FunRandomProgressionTooltipView", 
    "R", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "absolute_import", 
    "defineProgressionStatus", 
    "hasActiveProgression", 
    "packInfiniteProgressionStage", 
    "packInfiniteProgressionState", 
    "packProgressionActiveStage", 
    "packProgressionState", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin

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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_overlap_controller.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "currentProgressionStage", 
    "getCurrentProgressionStageType", 
    "getProgressionStateType", 
    "onShowInfo", 
    "progressionState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_entry_point_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.currentProgressionStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getCurrentProgressionStageType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_entry_point_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getProgressionStateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_entry_point_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.progressionState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "setDisabledProgression", 
    "showActiveProgressionPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._rawUpdate

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._updateViewModel

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.setDisabledProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomProgressionTooltipView__invalidateAll", 
    "_FunRandomProgressionTooltipView__invalidateTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_progression_tooltip_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_progression_tooltip_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin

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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent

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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.defineProgressionStatus

- Kind: function
- Signature: (progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packInfiniteProgressionStage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "progression", 
      "stageModel", 
      "isSpecial", 
      "tooltips"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packInfiniteProgressionState

- Kind: function
- Signature: (progression, stateModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "progression", 
      "stateModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packProgressionActiveStage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "progression", 
      "stageModel", 
      "isSpecial", 
      "tooltips"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.packProgressionState

- Kind: function
- Signature: (progression, stateModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "progression", 
      "stateModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 293, 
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

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getCurrentProgressionStageType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.getProgressionStateType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.currentProgressionStage (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel.progressionState (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionEntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — INHERITS → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.FunRandomProgressionTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._constructChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._getRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._initChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._registerChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._setChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependencies (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent.dependents (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_progression_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:54Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 61 relationships.
