# comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl runtime API

- Module: comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:52Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Comp7OverlapCtrlMixin", 
    "Comp7RootHangarState", 
    "OverlapCtrlMixin", 
    "absolute_import"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin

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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7RootHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7RootHangarState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7RootHangarState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin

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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateViewModelIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateWindowOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.deferUpdate

- Kind: method
- Signature: (self, updMethod, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.initOverlapCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.isUpdateQueued

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.queueUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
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

### comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.readyForAnimations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7RootHangarState — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7RootHangarState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7RootHangarState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:52Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
