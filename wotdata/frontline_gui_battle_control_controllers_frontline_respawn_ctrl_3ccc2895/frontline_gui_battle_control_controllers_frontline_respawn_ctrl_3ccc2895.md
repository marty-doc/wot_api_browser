# frontline.gui.battle_control.controllers.frontline_respawn_ctrl runtime API

- Module: frontline.gui.battle_control.controllers.frontline_respawn_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:03Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseRespawnsController", 
    "BigWorld", 
    "EB_MAX_RESPAWN_LANE_IDX", 
    "EB_MIN_RESPAWN_LANE_IDX", 
    "FrontlineRespawnsController", 
    "IBattleSessionProvider", 
    "IFrontlineRespawnView", 
    "IRespawnView", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "R", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency"
  ]
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "_BaseRespawnsController__battleCtx", 
    "_BaseRespawnsController__battleSession", 
    "_BaseRespawnsController__clearRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__cooldowns", 
    "_BaseRespawnsController__cooldownsManager", 
    "_BaseRespawnsController__eManager", 
    "_BaseRespawnsController__hide", 
    "_BaseRespawnsController__isShowUiAllowed", 
    "_BaseRespawnsController__isUIInited", 
    "_BaseRespawnsController__isUiShown", 
    "_BaseRespawnsController__limits", 
    "_BaseRespawnsController__onRoundFinished", 
    "_BaseRespawnsController__playerRespawnLives", 
    "_BaseRespawnsController__postProgressionCtrl", 
    "_BaseRespawnsController__refresh", 
    "_BaseRespawnsController__respawnInfo", 
    "_BaseRespawnsController__respawnSoundNotificationCallbackID", 
    "_BaseRespawnsController__respawnSoundNotificationRequest", 
    "_BaseRespawnsController__setRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__setShowUiAllowed", 
    "_BaseRespawnsController__setupsIndexes", 
    "_BaseRespawnsController__startTimer", 
    "_BaseRespawnsController__stopTimer", 
    "_BaseRespawnsController__timerCallback", 
    "_BaseRespawnsController__triggerRespawnSoundNotification", 
    "_BaseRespawnsController__updateRespawnInfoExt", 
    "_BaseRespawnsController__vehicles", 
    "_show", 
    "chooseVehicleForRespawn", 
    "getControllerID", 
    "getLimits", 
    "isRespawnVisible", 
    "movingToRespawn", 
    "onPlayerRespawnLivesUpdated", 
    "onRespawnInfoUpdated", 
    "onRespawnVehiclesUpdated", 
    "onRespawnVisibilityChanged", 
    "onTeamRespawnLivesRestored", 
    "onVehicleDeployed", 
    "playerLives", 
    "respawnInfo", 
    "respawnPlayer", 
    "restoredTeamRespawnLives", 
    "sendSwitchVehSetupsLayout", 
    "setViewComponents", 
    "showUiAllowed", 
    "spawnVehicle", 
    "startControl", 
    "stopControl", 
    "switchVehSetupsLayout", 
    "updatePlayerRespawnLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits", 
    "vehicles"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.isRespawnVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.movingToRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.playerLives

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives

- Kind: method
- Signature: (self, teams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout

- Kind: method
- Signature: (self, vehCD, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.showUiAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.spawnVehicle

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout

- Kind: method
- Signature: (self, vehCD, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives

- Kind: method
- Signature: (self, respawnLives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLives"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns

- Kind: method
- Signature: (self, cooldowns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cooldowns"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles

- Kind: method
- Signature: (self, vehsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateVehicleLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.EB_MAX_RESPAWN_LANE_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.EB_MIN_RESPAWN_LANE_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontlineRespawnsController__onPlayerGroupsChanged", 
    "_FrontlineRespawnsController__onPlayerPhysicalLaneUpdated", 
    "_FrontlineRespawnsController__onPlayerRespawnLaneUpdated", 
    "_FrontlineRespawnsController__onRespawnInfoUpdated", 
    "_show", 
    "chooseVehicleForRespawn", 
    "requestPointForRespawn", 
    "respawnPlayer", 
    "sendSwitchVehSetupsLayout", 
    "sessionProvider", 
    "startControl", 
    "stopControl", 
    "updateRespawnInfo", 
    "updateVehicleLimits"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
  ]
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerGroupsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerPhysicalLaneUpdated

- Kind: method
- Signature: (self, laneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "laneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerRespawnLaneUpdated

- Kind: method
- Signature: (self, laneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "laneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onRespawnInfoUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.chooseVehicleForRespawn

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.requestPointForRespawn

- Kind: method
- Signature: (self, respawnZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.respawnPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.sendSwitchVehSetupsLayout

- Kind: method
- Signature: (self, vehCD, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateVehicleLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider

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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setLaneState", 
    "setRespawnInfo", 
    "setSelectedLane", 
    "setSelectedPoint"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
  ]
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setLaneState

- Kind: method
- Signature: (self, laneID, enabled, blockedText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "laneID", 
      "enabled", 
      "blockedText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedLane

- Kind: method
- Signature: (self, laneId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "laneId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedPoint

- Kind: method
- Signature: (self, pointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "hide", 
    "setBattleCtx", 
    "setLimits", 
    "setRespawnInfoExt", 
    "show", 
    "start", 
    "updateTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setRespawnInfoExt

- Kind: method
- Signature: (self, vehInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInfo", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "selectedID", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.start

- Kind: method
- Signature: (self, vehs, isLimited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehs", 
      "isLimited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.updateTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getControllerID (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.isRespawnVisible (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.movingToRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnPlayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.setViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.spawnVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateVehicleLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.playerLives (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnInfo (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.showUiAllowed (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.vehicles (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerGroupsChanged (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerPhysicalLaneUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerRespawnLaneUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onRespawnInfoUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.chooseVehicleForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.requestPointForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.respawnPlayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.sendSwitchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateVehicleLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController — INHERITS → frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setLaneState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedLane (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedPoint (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView — INHERITS → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setBattleCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — DECLARES_METHOD → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.updateTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:03Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 101 relationships.
