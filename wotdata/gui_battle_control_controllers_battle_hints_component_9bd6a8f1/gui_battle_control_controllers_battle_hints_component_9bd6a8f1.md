# gui.battle_control.controllers.battle_hints.component runtime API

- Module: gui.battle_control.controllers.battle_hints.component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:05Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.battle_hints.component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleHintComponent", 
    "BattleHintQueueParams", 
    "IBattleHintView", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getLogger", 
    "typing"
  ]
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent.getBattleHintsQueueParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintComponent.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_hintClass", 
    "_maxSize", 
    "_name", 
    "_queueClass", 
    "_queueId", 
    "_withFadeOut", 
    "createHint", 
    "createQueue", 
    "queueId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams.createHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "component", 
      "history", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams.createQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams.queueId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams"
}

### gui.battle_control.controllers.battle_hints.component.IBattleHintView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "hideHint", 
    "showHint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.component.IBattleHintView.hideHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleHintView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleHintView.showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleHintView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider"
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider"
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider"
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider"
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider"
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider"
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.component._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.battle_hints.component.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent._hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent._showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent.hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintComponent.showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintComponent — INHERITS → gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams.createHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams.createQueue (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams.queueId (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.BattleHintQueueParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.component.IBattleHintView — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleHintView.hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleHintView — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleHintView.showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleHintView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:05Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 55 relationships.
