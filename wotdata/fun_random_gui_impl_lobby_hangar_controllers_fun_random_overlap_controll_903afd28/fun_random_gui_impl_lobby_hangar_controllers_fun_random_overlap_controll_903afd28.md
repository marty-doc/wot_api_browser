# fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller runtime API

- Module: fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:52Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DefaultFunRandomHangarState", 
    "FunRandomOverlapCtrlMixin", 
    "OverlapCtrlMixin", 
    "absolute_import"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.DefaultFunRandomHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin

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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._updateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._updateViewModelIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._updateWindowOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.deferUpdate

- Kind: method
- Signature: (self, updMethod, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updMethod"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.initOverlapCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.isUpdateQueued

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.queueUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.readyForAnimations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.DefaultFunRandomHangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.OverlapCtrlMixin — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:52Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
