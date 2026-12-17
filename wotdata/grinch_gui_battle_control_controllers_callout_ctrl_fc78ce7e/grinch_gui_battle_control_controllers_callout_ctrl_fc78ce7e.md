# grinch.gui.battle_control.controllers.callout_ctrl runtime API

- Module: grinch.gui.battle_control.controllers.callout_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:04Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.callout_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CalloutController", 
    "GrinchCalloutController", 
    "absolute_import", 
    "createCalloutController"
  ]
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_CalloutController__activateListeners", 
    "_CalloutController__appLoader", 
    "_CalloutController__commendationsCtrl", 
    "_CalloutController__deactivateListeners", 
    "_CalloutController__delayOpenRadialMenu", 
    "_CalloutController__enabledForArenaBonusType", 
    "_CalloutController__executeHide", 
    "_CalloutController__guiLoader", 
    "_CalloutController__handleCalloutButtonEvent", 
    "_CalloutController__onBattleCommunicationChanged", 
    "_CalloutController__onCalloutHidingFinished", 
    "_CalloutController__onCommandReceived", 
    "_CalloutController__openRadialMenu", 
    "_CalloutController__openTabScreen", 
    "_CalloutController__setRadialMenuOpen", 
    "_isContainerStateOK", 
    "battleCommunications", 
    "clearViewComponents", 
    "fireCalloutDisplayEvent", 
    "getControllerID", 
    "handleCalloutAndRadialMenuKeyPress", 
    "handleTabScreenKeyPress", 
    "isCommendationCalloutActive", 
    "isRadialMenuOpened", 
    "resetRadialMenuData", 
    "sessionProvider", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__activateListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__deactivateListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__delayOpenRadialMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__enabledForArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__executeHide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "wasAnswered", 
      "commandReceived"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__handleCalloutButtonEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onBattleCommunicationChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCalloutHidingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openRadialMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openTabScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__setRadialMenuOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._isContainerStateOK

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.fireCalloutDisplayEvent

- Kind: method
- Signature: (isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isShown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleCalloutAndRadialMenuKeyPress

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleTabScreenKeyPress

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isCommendationCalloutActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController"
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isRadialMenuOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.resetRadialMenuData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onStop", 
      "reshow"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.setViewComponents

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.CalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_openRadialMenu"
  ], 
  "bases": [
    "gui.battle_control.controllers.callout_ctrl.CalloutController"
  ]
}

### grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController._openRadialMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.callout_ctrl.createCalloutController

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/callout_ctrl.py", 
    "first_line": 15, 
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

- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__activateListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__deactivateListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__delayOpenRadialMenu (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__enabledForArenaBonusType (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__executeHide (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__handleCalloutButtonEvent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onBattleCommunicationChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCalloutHidingFinished (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__onCommandReceived (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openRadialMenu (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__openTabScreen (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._CalloutController__setRadialMenuOpen (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController._isContainerStateOK (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.clearViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.fireCalloutDisplayEvent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleCalloutAndRadialMenuKeyPress (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.handleTabScreenKeyPress (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isRadialMenuOpened (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.resetRadialMenuData (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.setViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.callout_ctrl.CalloutController.isCommendationCalloutActive (Runtime property descriptor)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.callout_ctrl.CalloutController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController — DECLARES_METHOD → grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController._openRadialMenu (Runtime class dictionary)
- grinch.gui.battle_control.controllers.callout_ctrl.GrinchCalloutController — INHERITS → gui.battle_control.controllers.callout_ctrl.CalloutController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:04Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
