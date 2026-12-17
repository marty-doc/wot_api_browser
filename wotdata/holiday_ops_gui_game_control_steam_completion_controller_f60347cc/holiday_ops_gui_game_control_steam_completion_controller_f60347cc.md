# holiday_ops.gui.game_control.steam_completion_controller runtime API

- Module: holiday_ops.gui.game_control.steam_completion_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:58Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.steam_completion_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HOSteamCompletionController", 
    "IHolidayOpsTutorialController", 
    "SteamCompletionController", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_HOSteamCompletionController__nyTutorialController", 
    "isLockNotificationManagerNeeded"
  ], 
  "bases": [
    "gui.game_control.account_completion.SteamCompletionController"
  ]
}

### holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController"
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onFlybyFinished", 
    "onIntroEnd", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.canStartTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.inProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.markNameSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToOverview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.resetCameraToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.startIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraSwitchNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_SteamCompletionController__canSteamShadeShow", 
    "_SteamCompletionController__clear", 
    "_SteamCompletionController__connectionManager", 
    "_SteamCompletionController__onSpaceCreate", 
    "_SteamCompletionController__settingsCore", 
    "_SteamCompletionController__subscribe", 
    "_SteamCompletionController__unsubscribe", 
    "_hangarSpace", 
    "_itemsCache", 
    "_lobbyContext", 
    "_loginManager", 
    "_overlayController", 
    "_wgnpSteamAccCtrl", 
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISteamCompletionController"
  ]
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__canSteamShadeShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__onSpaceCreate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/account_completion.py", 
    "first_line": 139, 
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

- holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController — DECLARES_PROPERTY → holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController — INHERITS → gui.game_control.account_completion.SteamCompletionController (Runtime class __bases__)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__canSteamShadeShow (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__onSpaceCreate (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_METHOD → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_PROPERTY → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_PROPERTY → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_PROPERTY → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — DECLARES_PROPERTY → holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isSteamAccount (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController — INHERITS → skeletons.gui.game_control.ISteamCompletionController (Runtime class __bases__)
- holiday_ops.gui.game_control.steam_completion_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:58Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
