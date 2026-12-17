# comp7.gui.battle_control.controllers.repositories runtime API

- Module: comp7.gui.battle_control.controllers.repositories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:23Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### comp7.gui.battle_control.controllers.repositories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "Comp7AppearanceCacheController", 
    "Comp7BattleSoundController", 
    "Comp7ControllerRepository", 
    "Comp7VOIPController", 
    "Comp7VehicleBanController", 
    "IComp7Controller", 
    "PrebattleSetupController", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "reloadAppearance", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/appearance_cache_ctrls/comp7_appearance_cache_ctrl.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "oldStrCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/appearance_cache_ctrls/comp7_appearance_cache_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/appearance_cache_ctrls/comp7_appearance_cache_ctrl.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Comp7ControllerRepository__comp7Controller", 
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

### comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/controllers/repositories.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/controllers/repositories.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_Comp7VOIPController__VOIPManager", 
    "_Comp7VOIPController__arenaBonusType", 
    "_Comp7VOIPController__clearCooldown", 
    "_Comp7VOIPController__cooldownCallback", 
    "_Comp7VOIPController__getMessage", 
    "_Comp7VOIPController__handleKeyEvent", 
    "_Comp7VOIPController__isSoloPlayer", 
    "_Comp7VOIPController__isTeamChannelAvailable", 
    "_Comp7VOIPController__messageShown", 
    "_Comp7VOIPController__onChannelAvailable", 
    "_Comp7VOIPController__restoreChannelState", 
    "_Comp7VOIPController__sessionProvider", 
    "_Comp7VOIPController__subscribe", 
    "_Comp7VOIPController__tryActivateVOIP", 
    "_Comp7VOIPController__tryShowInfoMessage", 
    "_Comp7VOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
  ]
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__VOIPManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__arenaBonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__clearCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__isSoloPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__onChannelAvailable

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__restoreChannelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.startControl

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.toggleChannelConnection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "automatic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7VehicleBanController__updatePhase", 
    "bannedVehicles", 
    "candidatesForBan", 
    "chooseVehicleForBan", 
    "confirmBanVehicle", 
    "getArenaPrebattlePhase", 
    "getControllerID", 
    "getPlayerChoiceForBan", 
    "getVehicleCopies", 
    "isVehicleBanEnabled", 
    "startControl", 
    "stopControl", 
    "updatePlayersChoiceForBan", 
    "updateVehicleCopiesInfo", 
    "vehicleBanEndTime", 
    "vehiclePrepickEndTime", 
    "vehiclesListForBan"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.bannedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.candidatesForBan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.chooseVehicleForBan

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.confirmBanVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getArenaPrebattlePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getPlayerChoiceForBan

- Kind: method
- Signature: (self, playerDatabaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerDatabaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getVehicleCopies

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.isVehicleBanEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updatePlayersChoiceForBan

- Kind: method
- Signature: (self, playersChoiceForBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playersChoiceForBan"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updateVehicleCopiesInfo

- Kind: method
- Signature: (self, vehicleCopiesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCopiesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehicleBanEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclePrepickEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclesListForBan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PrebattleSetupController__extendWithDataFromList", 
    "_PrebattleSetupController__makeGUIVehicle", 
    "_PrebattleSetupController__sessionProvider", 
    "_PrebattleSetupController__updatePeriod", 
    "_updatePreBattleSetup", 
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getControllerID", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehicleHealth", 
    "getVehiclesList", 
    "invalidatePeriodInfo", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "setAvailableVehicles", 
    "setPeriodInfo", 
    "startControl", 
    "stopControl", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
  ]
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle

- Kind: method
- Signature: (vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__updatePeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._updatePreBattleSetup

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.chooseVehicle

- Kind: method
- Signature: (self, newCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.confirmVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentGUIVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extendWithDataFromList"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehicleHealth

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehiclesList

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isVehicleStateIndicatorAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setAvailableVehicles

- Kind: method
- Signature: (self, vehiclesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehiclesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.switchPrebattleSetup

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateConfirmationStatuses

- Kind: method
- Signature: (self, newStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateSpawnPoints

- Kind: method
- Signature: (self, spawnPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateVehicleInfo

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.py", 
    "first_line": 173, 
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

- comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository.create (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.reloadAppearance (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository._getAppearanceCacheController (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository.create (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__clearCooldown (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__getMessage (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__handleKeyEvent (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__isSoloPlayer (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__onChannelAvailable (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__restoreChannelState (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__subscribe (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__unsubscribe (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.arenaLoadCompleted (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.getControllerID (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__VOIPManager (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__arenaBonusType (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isJoined (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController — INHERITS → comp7_core.gui.battle_control.interfaces.IComp7VOIPController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.chooseVehicleForBan (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.confirmBanVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getArenaPrebattlePhase (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getControllerID (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getPlayerChoiceForBan (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getVehicleCopies (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updatePlayersChoiceForBan (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updateVehicleCopiesInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.bannedVehicles (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.candidatesForBan (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.isVehicleBanEnabled (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehicleBanEndTime (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclePrepickEndTime (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclesListForBan (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__updatePeriod (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._updatePreBattleSetup (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.chooseVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getControllerID (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehicleHealth (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehiclesList (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.invalidatePeriodInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setPeriodInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IPrebattleSetupController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:23Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 140 relationships.
