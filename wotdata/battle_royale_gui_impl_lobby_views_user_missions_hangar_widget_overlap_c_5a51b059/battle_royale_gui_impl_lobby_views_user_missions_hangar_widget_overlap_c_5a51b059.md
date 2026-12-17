# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl runtime API

- Module: battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:59Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleRoyaleHangarState", 
    "BattleRoyaleOverlapCtrlMixin", 
    "OverlapCtrlMixin", 
    "absolute_import"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleHangarState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleHangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/states.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateViewModelIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateWindowOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.deferUpdate

- Kind: method
- Signature: (self, updMethod, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.initOverlapCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.isUpdateQueued

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.queueUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.readyForAnimations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleHangarState — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleHangarState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleHangarState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:59Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
